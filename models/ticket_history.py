
from app import db
from datetime import datetime


class TicketHistory(db.Model):

    __tablename__ = "ticket_history"

    id = db.Column(db.Integer, primary_key=True)

    ticket_id = db.Column(
        db.Integer,
        db.ForeignKey("tickets.id"),
        nullable=False
    )

    changed_by = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    action = db.Column(db.String(100), nullable=False)

    old_value = db.Column(db.String(255), nullable=True)

    new_value = db.Column(db.String(255), nullable=True)

    changed_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )
