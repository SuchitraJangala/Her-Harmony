from flask import Flask
from flask_pymongo import PyMongo
from flask_cors import CORS   # added
from .config import Config

mongo = PyMongo()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    mongo.init_app(app)

    # Enable CORS so React (localhost:3000) can call Flask (localhost:5000)
    CORS(app)

    # Register blueprints
    from .routes.chatbot_routes import chatbot_bp
    from .routes.history_routes import history_bp
    from .routes.health_routes import health_bp

    app.register_blueprint(chatbot_bp, url_prefix="/api/chatbot")
    app.register_blueprint(history_bp, url_prefix="/api/history")
    app.register_blueprint(health_bp, url_prefix="/api/health")

    return app
