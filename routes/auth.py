
from flask import Blueprint, request, jsonify
from models import db, User

from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)

from flask_jwt_extended import create_access_token


# Create authentication blueprint
auth_bp = Blueprint('auth', __name__)

# =====================================
# 1. USER REGISTRATION API
# =====================================

@auth_bp.route('/register', methods=['POST'])
def register():

    # Get data from frontend
    data = request.get_json(silent=True)

    if not data:
        return jsonify({
            "message": "Please provide JSON data"
        }), 400

    name = data.get('name')
    email = data.get('email')
    password = data.get('password')

    # Check required fields
    if not name or not email or not password:
        return jsonify({
            "message": "Name, email and password are required"
        }), 400

    name = name.strip()
    email = email.strip().lower()

    if not name or not email:
        return jsonify({
            "message": "Name and email cannot be empty"
        }), 400

    if '@' not in email or '.' not in email.split('@')[-1]:
        return jsonify({
            "message": "Please enter a valid email"
        }), 400

    if len(password) < 8:
        return jsonify({
            "message": "Password must be at least 8 characters"
        }), 400

    # Check if email already exists
    existing_user = User.query.filter_by(
        email=email
    ).first()

    if existing_user:
        return jsonify({
            "message": "Email already registered"
        }), 409

    # Hash password for security
    hashed_password = generate_password_hash(password)

    # Create new user
    new_user = User(
        name=name,
        email=email,
        password_hash=hashed_password
    )

    # Save user in database
    try:
        db.session.add(new_user)
        db.session.commit()

    except Exception:
        db.session.rollback()

        return jsonify({
            "message": "Could not register user"
        }), 500

    return jsonify({
        "message": "Registration successful!",
        "user": {
            "id": new_user.id,
            "name": new_user.name,
            "email": new_user.email
        }
    }), 201


# =====================================
# 2. USER LOGIN API
# =====================================

@auth_bp.route('/login', methods=['POST'])
def login():

    # Get login details
    data = request.get_json(silent=True)

    if not data:
        return jsonify({
            "message": "Please provide JSON data"
        }), 400

    email = data.get('email')
    password = data.get('password')

    if not email or not password:
        return jsonify({
            "message": "Email and password are required"
        }), 400

    email = email.strip().lower()

    # Find user in database
    user = User.query.filter_by(
        email=email
    ).first()

    # Check email and password
    if not user or not check_password_hash(
        user.password_hash,
        password
    ):
        return jsonify({
            "message": "Invalid email or password"
        }), 401

    # Generate JWT token
    access_token = create_access_token(
        identity=str(user.id)
    )

    return jsonify({
        "message": "Login successful!",
        "access_token": access_token,
        "user": {
            "id": user.id,
            "name": user.name,
            "email": user.email
        }
    }), 200
