from pymongo import MongoClient
from config import Config

mongo_client = MongoClient(Config.MONGO_URI)
db = mongo_client['multitaskbot']

thumbs = db['thumbnails']

def save_thumbnail(user_id, file_id):
    thumbs.update_one({"user_id": user_id}, {"$set": {"file_id": file_id}}, upsert=True)

def get_thumbnail(user_id):
    data = thumbs.find_one({"user_id": user_id})
    return data["file_id"] if data else None

def delete_thumbnail(user_id):
    thumbs.delete_one({"user_id": user_id})
