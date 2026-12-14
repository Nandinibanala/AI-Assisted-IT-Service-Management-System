
from flask import Flask, jsonify, render_template
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, login_required, current_user
from config import Config
from sqlalchemy import text

db = SQLAlchemy()
login_manager = LoginManager()


def create_app():
    app = Flask(__name__, template_folder="../templates")
    app.config.from_object(Config)

    db.init_app(app)
    login_manager.init_app(app)

    @login_manager.unauthorized_handler
    def unauthorized():
        return jsonify({
            "message": "Authentication required. Please login."
        }), 401

    from routes.auth import auth
    from routes.role_routes import roles
    from routes.ticket_routes import tickets

    app.register_blueprint(auth, url_prefix="/api/auth")
    app.register_blueprint(roles, url_prefix="/api")
    app.register_blueprint(tickets, url_prefix="/api")

    with app.app_context():

        from models.user import User
        from models.tickets import Ticket
        from models.ticket_history import TicketHistory

        db.create_all()
        db.session.execute(text("SELECT 1"))

        print("MySQL Database Connected Successfully!")
        print("All database tables ready!")
        print("Authentication routes registered!")
        print("Role-based routes registered!")
        print("Ticket routes registered!")

    @app.route("/")
    def home():
        return render_template("login.html")

    # ADMIN DASHBOARD
    @app.route("/admin-dashboard")
    @login_required
    def admin_dashboard():
        if current_user.role != "admin":
            return "Access Denied", 403

        return render_template("admin_dashboard.html")

    # EMPLOYEE DASHBOARD
    @app.route("/employee-dashboard")
    @login_required
    def employee_dashboard():
        if current_user.role != "employee":
            return "Access Denied", 403

        return render_template("employee_dashboard.html")

    return app


@login_manager.user_loader
def load_user(user_id):
    from models.user import User
    return db.session.get(User, int(user_id))
