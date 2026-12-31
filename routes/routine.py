
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import db, Routine
import json

routine_bp = Blueprint('routine', __name__)


# CREATE ROUTINE
@routine_bp.route('/routines', methods=['POST'])
@jwt_required()
def create_routine():

    user_id = int(get_jwt_identity())

    data = request.get_json()

    if not data or 'routine_data' not in data:
        return jsonify({
            "message": "routine_data is required"
        }), 400

    routine = Routine(
        user_id=user_id,
        routine_data=json.dumps(data['routine_data'])
    )

    db.session.add(routine)
    db.session.commit()

    return jsonify({
        "message": "Routine created successfully",
        "routine_id": routine.id,
        "routine_data": data['routine_data']
    }), 201


# VIEW ALL ROUTINES
@routine_bp.route('/routines', methods=['GET'])
@jwt_required()
def get_routines():

    user_id = int(get_jwt_identity())

    routines = Routine.query.filter_by(user_id=user_id).all()

    result = []

    for routine in routines:
        result.append({
            "id": routine.id,
            "routine_data": json.loads(routine.routine_data)
        })

    return jsonify({
        "routines": result
    }), 200
