from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client.sentiment_db
collection = db.reviews

def save_result(text, sentiment, score):
    collection.insert_one({
        "text": text,
        "sentiment": sentiment,
        "score": score
    })

def get_all_results():
    return list(collection.find({}, {"_id": 0}))
