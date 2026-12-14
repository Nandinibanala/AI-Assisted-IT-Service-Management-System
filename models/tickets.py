
from app import db
from datetime import datetime, timedelta


class Ticket(db.Model):

    __tablename__ = "tickets"

    id = db.Column(db.Integer, primary_key=True)

    title = db.Column(db.String(200), nullable=False)

    description = db.Column(db.Text, nullable=False)

    category = db.Column(db.String(100), default="General")

    priority = db.Column(db.String(20), default="Medium")

    status = db.Column(db.String(30), default="Open")

    created_by = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    assigned_to = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=True
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    updated_at = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )

    # SLA deadline
    sla_deadline = db.Column(
        db.DateTime,
        nullable=True
    )

    # Ticket resolution time
    resolved_at = db.Column(
        db.DateTime,
        nullable=True
    )

    @property
    def is_overdue(self):
        return (
            self.sla_deadline is not None
            and datetime.utcnow() > self.sla_deadline
            and self.status not in ["Resolved", "Closed"]
        )
