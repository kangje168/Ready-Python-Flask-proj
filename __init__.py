
import os
from flask import Flask, jsonify
from app.config import DevelopmentConfig, ProductionConfig, TestingConfig
from app.extensions import db, migrate, jwt, init_redis
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

def create_app(config_class=DevelopmentConfig):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Initialize Flask extensions
    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)
    init_redis(app)

    # Register blueprints
    from app.routes.auth import auth_bp
    from app.routes.data_processing import data_processing_bp
    app.register_blueprint(auth_bp, url_prefix="/api/auth")
    app.register_blueprint(data_processing_bp, url_prefix="/api/data")

    # JWT error handlers
    @jwt.unauthorized_loader
    def unauthorized_response(callback):
        return jsonify({"message": "Missing Authorization Header"}), 401

    @jwt.invalid_token_loader
    def invalid_token_response(callback):
        return jsonify({"message": "Signature verification failed"}), 400

    @jwt.expired_token_loader
    def expired_token_response(callback):
        return jsonify({"message": "Token has expired"}), 401

    return app
