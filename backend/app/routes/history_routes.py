from flask import Blueprint, jsonify
from app.services.history_service import get_history

history_bp = Blueprint("history", __name__)

@history_bp.route("/", methods=["GET"])
def fetch_history():
    history = get_history()
    return jsonify(history)
