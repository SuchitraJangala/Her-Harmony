from app import mongo

def create_user(user_data):
    mongo.db.users.insert_one(user_data)
