import os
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

    def LaunchGame(self):
        db = self.mongoClient["game_db"]

        while True:
            self.player = None
            while self.player is None:
                choix = Affichage.display_vue(VueEcranTitre(), 4)
                if choix == 0:
                    nom = Affichage.demander_input("Entrez le nom du joueur: ").strip()
                    while len(nom) < 3 or len(nom) > 20 or db["scores"].find_one({"player_name": nom}):
                        nom = Affichage.demander_input("Nom invalide ou déjà utilisé, réessayez: ").strip()
                    self.player = Player(nom)
                    self.player.CreateTeam()
                    self.vague = Vague()
                elif choix == 1:
                    self.LoadGame()
                elif choix == 2:
                    self.ShowLeaderboard()
                elif choix == 3:
                    self.Exit()

            while self.player.IsTeamAlive():
                if len(self.vague.monsters) == 0:
                    self.vague.PickEnemies(get_vague_monsters(self.vague.vague_actuel))
                self.SaveGame()

                if self.vague.PlayVague(self.player):
                    butin = []
                    for monstre in self.vague.monsters:
                        butin += monstre.DropLoot()
                    self.player.inventory += butin

                    texte = "Butin : rien"
                    if len(butin) > 0:
                        texte = "Butin : " + ", ".join([item.name for item in butin])
                    Affichage.display_vue(VueInfoTour(self.player.team, texte, self.vague.monsters), 1)

                    self.player.score += 1
                    self.vague.vague_actuel += 1
                    self.vague.monsters = []

            score = ScoreDB(player_name=self.player.name, score=self.player.score)
            db["scores"].insert_one(score.__dict__())
            db["saves"].delete_one({"player_name": self.player.name})

            if Affichage.display_vue(VueGameOver(), 2) == 1:
                self.Exit()