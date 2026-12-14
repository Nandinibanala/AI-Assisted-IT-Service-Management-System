
from functools import wraps
from flask import jsonify
from flask_login import current_user


def role_required(required_role):

    def decorator(function):

        @wraps(function)
        def wrapper(*args, **kwargs):

            # Check whether user is logged in
            if not current_user.is_authenticated:
                return jsonify({
                    "message": "Please login first."
                }), 401

            # Check user role
            if current_user.role != required_role:
                return jsonify({
                    "message": "Access denied. Insufficient permissions."
                }), 403

            return function(*args, **kwargs)

        return wrapper

    return decorator
