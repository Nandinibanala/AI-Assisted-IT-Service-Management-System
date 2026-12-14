
from flask import Blueprint, jsonify
from flask_login import login_required, current_user
from sqlalchemy import func

from app import db
from models.tickets import Ticket
from models.user import User
from services.auth_services import role_required

roles = Blueprint("roles", __name__)


# ADMIN DASHBOARD
@roles.route("/admin/dashboard", methods=["GET"])
@login_required
@role_required("admin")
def admin_dashboard():

    total = Ticket.query.count()

    open_count = Ticket.query.filter_by(status="Open").count()

    progress_count = Ticket.query.filter_by(
        status="In Progress"
    ).count()

    resolved_count = Ticket.query.filter_by(
        status="Resolved"
    ).count()

    closed_count = Ticket.query.filter_by(
        status="Closed"
    ).count()

    overdue_count = sum(
        1 for ticket in Ticket.query.all()
        if ticket.is_overdue
    )

    priority_counts = dict(
        db.session.query(
            Ticket.priority, func.count(Ticket.id)
        ).group_by(Ticket.priority).all()
    )

    category_counts = dict(
        db.session.query(
            Ticket.category, func.count(Ticket.id)
        ).group_by(Ticket.category).all()
    )

    return jsonify({
        "total_tickets": total,
        "open_tickets": open_count,
        "in_progress_tickets": progress_count,
        "resolved_tickets": resolved_count,
        "closed_tickets": closed_count,
        "overdue_tickets": overdue_count,
        "priority_wise": priority_counts,
        "category_wise": category_counts
    }), 200


# EMPLOYEE DASHBOARD
@roles.route("/employee/dashboard", methods=["GET"])
@login_required
@role_required("employee")
def employee_dashboard():

    employee_tickets = Ticket.query.filter(
        db.or_(
            Ticket.created_by == current_user.id,
            Ticket.assigned_to == current_user.id
        )
    )

    total = employee_tickets.count()

    open_count = employee_tickets.filter_by(
        status="Open"
    ).count()

    progress_count = employee_tickets.filter_by(
        status="In Progress"
    ).count()

    resolved_count = employee_tickets.filter_by(
        status="Resolved"
    ).count()

    closed_count = employee_tickets.filter_by(
        status="Closed"
    ).count()

    overdue_count = sum(
        1 for ticket in employee_tickets.all()
        if ticket.is_overdue
    )

    return jsonify({
        "message": "Welcome to Employee Dashboard!",
        "access": "Employee",
        "permissions": [
            "Create tickets",
            "View own tickets",
            "View assigned tickets",
            "Update assigned tickets",
            "Track ticket status",
            "View ticket history"
        ],
        "statistics": {
            "total_tickets": total,
            "open_tickets": open_count,
            "in_progress_tickets": progress_count,
            "resolved_tickets": resolved_count,
            "closed_tickets": closed_count,
            "overdue_tickets": overdue_count
        }
    }), 200


# ADMIN: VIEW ALL EMPLOYEES
@roles.route("/admin/employees", methods=["GET"])
@login_required
@role_required("admin")
def get_employees():

    employees = User.query.filter_by(
        role="employee"
    ).all()

    return jsonify([
        {
            "id": employee.id,
            "username": employee.username,
            "email": employee.email
        }
        for employee in employees
    ]), 200
