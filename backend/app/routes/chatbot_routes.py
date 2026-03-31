from flask import Blueprint, request, jsonify
from app.services.llm_service import generate_response
from app.services.risk_assessment import assess_risk
from app.services.history_service import save_history

chatbot_bp = Blueprint("chatbot", __name__)

@chatbot_bp.route("/predict", methods=["POST"])
def predict_condition():
    data = request.json
    user_input = data.get("answers", {})

    age = int(user_input.get("age", 0)) if user_input.get("age") else None
    weight = int(user_input.get("weight", 0)) if user_input.get("weight") else None
    sleep_hours = int(user_input.get("sleep_hours", 0)) if user_input.get("sleep_hours") else None

    condition, risk_level = assess_risk(user_input)
    response = generate_response(condition, risk_level)

    # Lifestyle modifiers
    if age and age > 40:
        risk_level += " (age-related)"
        response["diet"] += " Include calcium and vitamin D."
    if weight and weight > 80:
        risk_level += " (weight-related)"
        response["diet"] += " Focus on weight management diet."
    if sleep_hours and sleep_hours < 6:
        risk_level += " (sleep-related)"
        response["yoga"] += " Add relaxation and sleep hygiene practices."

    save_history(user_input, condition, risk_level, response)

    return jsonify({
        "condition": condition,
        "risk_level": risk_level,
        "recommendations": response
    })
