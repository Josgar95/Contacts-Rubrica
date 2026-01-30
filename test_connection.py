from pymongo import MongoClient

try:
    client = MongoClient("mongodb://localhost:27017/", serverSelectionTimeoutMS=2000)
    client.server_info()  # forza la connessione
    print("Connection OK! MongoDB is running.")
except Exception as e:
    print("Connection FAILED:", e)
