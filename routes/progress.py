
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import db, Progress
from datetime import datetime, date, timedelta

progress_bp = Blueprint('progress', __name__)

print("PROGRESS.PY LOADED SUCCESSFULLY")
# ADD PROGRESS
@progress_bp.route('/progress', methods=['POST'])
@jwt_required()
def add_progress():

    user_id = int(get_jwt_identity())
    data = request.get_json(silent=True)

    if not data:
        return jsonify({"message": "JSON data required"}), 400

    activity = data.get('activity')
    date_value = data.get('date')

    if not activity or not date_value:
        return jsonify({
            "message": "Activity and date are required"
        }), 400

    activity = activity.strip()

    try:
        progress_date = datetime.strptime(
            date_value, '%Y-%m-%d'
        ).date()
    except (ValueError, TypeError):
        return jsonify({
            "message": "Date must use YYYY-MM-DD format"
        }), 400

    # Check whether this activity already exists
    existing_progress = Progress.query.filter_by(
        user_id=user_id,
        activity=activity,
        date=progress_date
    ).first()

    if existing_progress:
        return jsonify({
            "message": "This activity is already saved for this date."
        }), 409

    # Save new activity
    progress = Progress(
        user_id=user_id,
        activity=activity,
        date=progress_date
    )

    db.session.add(progress)
    db.session.commit()

    return jsonify({
        "message": "Progress added successfully",
        "progress_id": progress.id
    }), 201


# VIEW PROGRESS
@progress_bp.route('/progress', methods=['GET'])
@jwt_required()
def get_progress():

    user_id = int(get_jwt_identity())

    records = Progress.query.filter_by(
        user_id=user_id
    ).order_by(Progress.date.desc()).all()

    result = []

    for record in records:
        result.append({
            "id": record.id,
            "activity": record.activity,
            "date": record.date.isoformat() if record.date else None
        })

    return jsonify({
        "progress": result
    }), 200
from datetime import date, timedelta

@progress_bp.route('/progress/weekly', methods=['GET'])
@jwt_required()
def get_weekly_progress():
    user_id = int(get_jwt_identity())

    today = date.today()
    week_start = today - timedelta(days=today.weekday())

    records = Progress.query.filter(
        Progress.user_id == user_id,
        Progress.date >= week_start,
        Progress.date <= today
    ).all()

    return jsonify({
        "week_start": week_start.isoformat(),
        "week_end": today.isoformat(),
        "total_activities": len(records),
        "activities": [
            {
                "id": record.id,
                "activity": record.activity,
                "date": record.date.isoformat()
            }
            for record in records
        ]
    }), 200