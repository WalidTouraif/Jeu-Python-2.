import pymongo
from donnees import get_characters, get_items, get_vague_monsters
from affichage import Affichage
from model import SaveDB, CharacterSaveDB, MonsterSaveDB, ScoreDB
from player import Player
from vague import Vague
from vues import VueEcranTitre, VueLeaderboard, VueGameOver, VueChargerSauvegarde, VueQuitter, VueInfoTour


class Game:
    def __init__(self):
        self.player = None
        self.mongoClient = pymongo.MongoClient(os.getenv("MONGO_URL"))
        self.vague = Vague()