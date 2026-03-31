from flask import Blueprint, jsonify
from app.services.recommendation_service import get_general_recommendations

health_bp = Blueprint("health", __name__)

@health_bp.route("/recommendations", methods=["GET"])
def recommendations():
    return jsonify(get_general_recommendations())
