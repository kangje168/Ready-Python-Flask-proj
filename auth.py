
from flask import Blueprint, request, jsonify
from app.services.auth_service import AuthService
from app.schemas.schemas import UserSchema
from marshmallow import ValidationError

auth_bp = Blueprint('auth', __name__)
user_schema = UserSchema()

@auth_bp.route('/register', methods=['POST'])
def register():
    try:
        data = user_schema.load(request.json)
    except ValidationError as err:
        return jsonify(err.messages), 400
    
    response, status_code = AuthService.register_user(data['username'], data['email'], data['password'])
    return jsonify(response), status_code

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.json
    if not data or not data.get('username') or not data.get('password'):
        return jsonify({"message": "Missing username or password"}), 400
    
    response, status_code = AuthService.login_user(data['username'], data['password'])
    return jsonify(response), status_code
