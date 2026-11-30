import os
from typing import List
from pymongo import MongoClient
from game_classes import Character, Equipable, Consumable

client: MongoClient = MongoClient(os.getenv("MONGO_URL", "mongodb://localhost:27017"))
db = client["game_db"]


def get_characters() -> List[Character]:
    liste = []
    for d in db["characters"].find():
        liste.append(Character(name=d["name"], hp=d["hp"], max_hp=d["hp"],
                               attack=d["attack"], defense=d["defense"]))
    return liste


def get_items() -> dict:
    # chance de drop de chaque rarete (0.7, 0.25, ...)
    taux = {}
    for r in db["rarities"].find():
        taux[r["name"]] = r["drop_rate"]

    items = {}
    for d in db["items"].find():
        description = "Objet de type " + d["item_type"]
        if d["consumable"]:
            classe = Consumable
        else:
            classe = Equipable
        items[d["name"]] = classe(name=d["name"], description=description,
                                  drop_rate=taux[d["rarity"]], rarity=d["rarity"],
                                  item_type=d["item_type"], stats=d["effect"])
    return items


def get_difficulty_data(lap: int) -> dict:
    return db["difficulty"].find_one({"lap": lap})


def get_vague_monsters(numero: int) -> list:
    for v in db["vagues"].find():
        if v["start_number"] <= numero <= v["end_number"]:
            return v["monsters"]
    # apres la derniere vague on garde le dernier groupe
    dernier = db["vagues"].find_one(sort=[("end_number", -1)])
    return dernier["monsters"]