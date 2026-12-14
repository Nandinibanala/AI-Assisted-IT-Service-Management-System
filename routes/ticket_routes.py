
from datetime import datetime, timedelta

from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user

from app import db
from models.tickets import Ticket
from models.ticket_history import TicketHistory
from services.ticket_classifier import classify_ticket

tickets = Blueprint("tickets", __name__)

SLA_HOURS = {
    "Critical": 4,
    "High": 8,
    "Medium": 24,
    "Low": 48
}


# CREATE TICKET
@tickets.route("/tickets", methods=["POST"])
@login_required
def create_ticket():

    data = request.get_json()

    if not data:
        return jsonify({"message": "Request body is required"}), 400

    title = data.get("title")
    description = data.get("description")
    priority = data.get("priority", "Medium")

    if not title or not description:
        return jsonify({"message": "Title and description are required"}), 400

    if priority not in SLA_HOURS:
        return jsonify({"message": "Invalid priority"}), 400

    predicted_category = classify_ticket(description)

    sla_deadline = datetime.utcnow() + timedelta(
        hours=SLA_HOURS[priority]
    )

    ticket = Ticket(
        title=title,
        description=description,
        category=predicted_category,
        priority=priority,
        created_by=current_user.id,
        sla_deadline=sla_deadline
    )

    db.session.add(ticket)
    db.session.commit()

    return jsonify({
        "message": "Ticket created successfully",
        "ticket_id": ticket.id,
        "category": ticket.category,
        "priority": ticket.priority,
        "sla_deadline": ticket.sla_deadline.isoformat()
    }), 201


# VIEW TICKETS
@tickets.route("/tickets", methods=["GET"])
@login_required
def get_tickets():

    if current_user.role == "admin":
        ticket_list = Ticket.query.all()
    else:
        ticket_list = Ticket.query.filter(
            db.or_(
                Ticket.created_by == current_user.id,
                Ticket.assigned_to == current_user.id
            )
        ).all()

    return jsonify([
        {
            "id": ticket.id,
            "title": ticket.title,
            "description": ticket.description,
            "category": ticket.category,
            "priority": ticket.priority,
            "status": ticket.status,
            "created_by": ticket.created_by,
            "assigned_to": ticket.assigned_to,
            "sla_deadline": (
                ticket.sla_deadline.isoformat()
                if ticket.sla_deadline else None
            ),
            "resolved_at": (
                ticket.resolved_at.isoformat()
                if ticket.resolved_at else None
            ),
            "is_overdue": ticket.is_overdue
        }
        for ticket in ticket_list
    ]), 200


# UPDATE TICKET WITH HISTORY TRACKING
@tickets.route("/tickets/<int:ticket_id>", methods=["PATCH"])
@login_required
def update_ticket(ticket_id):

    ticket = Ticket.query.get_or_404(ticket_id)

    if (
        current_user.role != "admin"
        and ticket.created_by != current_user.id
        and ticket.assigned_to != current_user.id
    ):
        return jsonify({"message": "Access denied"}), 403

    data = request.get_json() or {}

    old_priority = ticket.priority
    old_status = ticket.status
    old_assigned_to = ticket.assigned_to

    if "priority" in data:

        if data["priority"] not in SLA_HOURS:
            return jsonify({"message": "Invalid priority"}), 400

        ticket.priority = data["priority"]

        ticket.sla_deadline = datetime.utcnow() + timedelta(
            hours=SLA_HOURS[ticket.priority]
        )

    if "status" in data:

        if data["status"] not in [
            "Open", "In Progress", "Resolved", "Closed"
        ]:
            return jsonify({"message": "Invalid status"}), 400

        ticket.status = data["status"]

        if ticket.status in ["Resolved", "Closed"]:
            if ticket.resolved_at is None:
                ticket.resolved_at = datetime.utcnow()
        else:
            ticket.resolved_at = None

    if "assigned_to" in data:

        if current_user.role != "admin":
            return jsonify({
                "message": "Only admins can assign tickets"
            }), 403

        from models.user import User

        employee = db.session.get(User, data["assigned_to"])

        if not employee or employee.role != "employee":
            return jsonify({"message": "Employee not found"}), 404

        ticket.assigned_to = employee.id

    # SAVE PRIORITY HISTORY
    if old_priority != ticket.priority:
        db.session.add(TicketHistory(
            ticket_id=ticket.id,
            changed_by=current_user.id,
            action="Priority Updated",
            old_value=old_priority,
            new_value=ticket.priority
        ))

    # SAVE STATUS HISTORY
    if old_status != ticket.status:
        db.session.add(TicketHistory(
            ticket_id=ticket.id,
            changed_by=current_user.id,
            action="Status Updated",
            old_value=old_status,
            new_value=ticket.status
        ))

    # SAVE ASSIGNMENT HISTORY
    if old_assigned_to != ticket.assigned_to:
        db.session.add(TicketHistory(
            ticket_id=ticket.id,
            changed_by=current_user.id,
            action="Ticket Assigned",
            old_value=str(old_assigned_to) if old_assigned_to else None,
            new_value=str(ticket.assigned_to) if ticket.assigned_to else None
        ))

    db.session.commit()

    return jsonify({
        "message": "Ticket updated successfully",
        "ticket_id": ticket.id,
        "priority": ticket.priority,
        "status": ticket.status,
        "assigned_to": ticket.assigned_to,
        "sla_deadline": (
            ticket.sla_deadline.isoformat()
            if ticket.sla_deadline else None
        ),
        "resolved_at": (
            ticket.resolved_at.isoformat()
            if ticket.resolved_at else None
        ),
        "is_overdue": ticket.is_overdue
    }), 200


# VIEW TICKET HISTORY
@tickets.route("/tickets/<int:ticket_id>/history", methods=["GET"])
@login_required
def get_ticket_history(ticket_id):

    ticket = Ticket.query.get_or_404(ticket_id)

    if (
        current_user.role != "admin"
        and ticket.created_by != current_user.id
        and ticket.assigned_to != current_user.id
    ):
        return jsonify({"message": "Access denied"}), 403

    history = TicketHistory.query.filter_by(
        ticket_id=ticket_id
    ).order_by(TicketHistory.changed_at.desc()).all()

    return jsonify([
        {
            "action": item.action,
            "old_value": item.old_value,
            "new_value": item.new_value,
            "changed_by": item.changed_by,
            "changed_at": item.changed_at.isoformat()
        }
        for item in history
    ]), 200
