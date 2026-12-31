from flask import Blueprint, request, jsonify

from flask_jwt_extended import (
    jwt_required,
    get_jwt_identity
)

from models import db, User, Profile


# Create profile blueprint
profile_bp = Blueprint('profile', __name__)


# =====================================
# 1. VIEW USER PROFILE API
# =====================================

@profile_bp.route('/profile', methods=['GET'])
@jwt_required()
def get_profile():

    # Get logged-in user's ID from JWT
    user_id = int(get_jwt_identity())

    # Find user in database
    user = User.query.get(user_id)

    if not user:
        return jsonify({
            "message": "User not found"
        }), 404

    # Find user's profile
    profile = Profile.query.filter_by(
        user_id=user_id
    ).first()

    # Return profile information
    return jsonify({
        "message": "Profile fetched successfully",
        "user": {
            "id": user.id,
            "name": user.name,
            "email": user.email
        },
        "profile": {
            "preferences": profile.preferences if profile else None,
            "activity_level": profile.activity_level if profile else None
        }
    }), 200


# =====================================
# 2. UPDATE USER PROFILE API
# =====================================

@profile_bp.route('/profile', methods=['PUT'])
@jwt_required()
def update_profile():

    # Get logged-in user's ID
    user_id = int(get_jwt_identity())

    # Get JSON data
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "message": "Please provide valid JSON data"
        }), 400

    # Find existing profile
    profile = Profile.query.filter_by(
        user_id=user_id
    ).first()

    # Create profile if it does not exist
    if profile is None:
        profile = Profile(user_id=user_id)
        db.session.add(profile)

    # Update preferences
    if 'preferences' in data:

        preferences = data['preferences']

        if preferences is not None and not isinstance(preferences, str):
            return jsonify({
                "message": "Preferences must be text"
            }), 400

        profile.preferences = preferences

    # Update activity level
    if 'activity_level' in data:

        activity_level = data['activity_level']

        allowed_levels = [
            "beginner",
            "moderate",
            "active"
        ]

        if activity_level not in allowed_levels:
            return jsonify({
                "message": "Choose beginner, moderate or active"
            }), 400

        profile.activity_level = activity_level

    # Save changes
    try:
        db.session.commit()

    except Exception:
        db.session.rollback()

        return jsonify({
            "message": "Could not update profile"
        }), 500

    return jsonify({
        "message": "Profile updated successfully",
        "profile": {
            "preferences": profile.preferences,
            "activity_level": profile.activity_level
        }
    }), 200
