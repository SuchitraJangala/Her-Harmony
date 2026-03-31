from app import mongo

def save_history(user_input, condition, risk_level, response):
    mongo.db.history.insert_one({
        "user_input": user_input,
        "condition": condition,
        "risk_level": risk_level,
        "recommendations": response
    })

def get_history():
    return list(mongo.db.history.find({}, {"_id": 0}))
