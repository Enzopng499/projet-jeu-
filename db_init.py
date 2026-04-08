from pymongo import MongoClient
from model import personnage, monstre

client = MongoClient("mongodb://localhost:27017/")
db = client["bdd_python"]

if db["personnages"].count_documents({}) == 0:
    db["personnages"].insert_many(personnage)
    print("Personnages insérés.")

if db["monstres"].count_documents({}) == 0:
    db["monstres"].insert_many(monstre)
    print("Monstres insérés.")