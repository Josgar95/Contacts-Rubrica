from pymongo import MongoClient
# Funzione per ottenere il database e comunicare con esso

def get_db():
    client = MongoClient("mongodb://localhost:27017/")
    return client["contacts_db"]