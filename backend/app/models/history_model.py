from app import mongo

def save_entry(entry):
    mongo.db.history.insert_one(entry)
