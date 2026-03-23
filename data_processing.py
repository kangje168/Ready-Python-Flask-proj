
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.services.data_service import DataService
from app.schemas.schemas import DataTaskSchema
from marshmallow import ValidationError

data_processing_bp = Blueprint('data_processing', __name__)
task_schema = DataTaskSchema()
tasks_schema = DataTaskSchema(many=True)

@data_processing_bp.route('/tasks', methods=['POST'])
@jwt_required()
def create_task():
    user_id = get_jwt_identity()
    try:
        data = task_schema.load(request.json)
    except ValidationError as err:
        return jsonify(err.messages), 400
    
    task = DataService.create_task(user_id, data['task_name'])
    return jsonify(task_schema.dump(task)), 201

@data_processing_bp.route('/tasks', methods=['GET'])
@jwt_required()
def list_tasks():
    user_id = get_jwt_identity()
    tasks = DataService.list_user_tasks(user_id)
    return jsonify(tasks_schema.dump(tasks)), 200

@data_processing_bp.route('/tasks/<int:task_id>', methods=['GET'])
@jwt_required()
def get_task(task_id):
    task_data = DataService.get_task_status(task_id)
    if not task_data:
        return jsonify({"message": "Task not found"}), 404
    return jsonify(task_data), 200
