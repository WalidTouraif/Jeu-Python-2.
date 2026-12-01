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

    def SaveGame(self):
        db = self.mongoClient["game_db"]
        equipe = [CharacterSaveDB(p.name, p.hp, p.equipement) for p in self.player.team]
        monsters = [MonsterSaveDB(m.name, m.hp) for m in self.vague.monsters]
        save = SaveDB(self.player.name, self.player.score, equipe, monsters, self.player.inventory)

        db["saves"].delete_one({"player_name": self.player.name})
        db["saves"].insert_one(save.__dict__())

    def LoadGame(self):
        db = self.mongoClient["game_db"]
        docs = list(db["saves"].find())
        if len(docs) == 0:
            Affichage.console.print(Affichage.show_error("Aucune sauvegarde disponible"))
            Affichage.demander_input("Appuyez sur Entrée pour continuer...")
            return

        items = get_items()
        sauvegardes = []
        for d in docs:
            equipe = [CharacterSaveDB(p["name"], p["hp"], [items[nom] for nom in p["equipement"]]) for p in d["equipe"]]
            monsters = [MonsterSaveDB(m["name"], m["hp"]) for m in d["monsters"]]
            inventaire = [items[nom] for nom in d["inventaire"]]
            sauvegardes.append(SaveDB(d["player_name"], d["score"], equipe, monsters, inventaire))

        index = Affichage.display_vue(VueChargerSauvegarde(sauvegardes), len(sauvegardes))
        if index is None:
            return
        d = docs[index]

        player = Player(d["player_name"])
        player.score = d["score"]
        persos = get_characters()
        for s in d["equipe"]:
            for perso in persos:
                if perso.name == s["name"]:
                    for nom in s["equipement"]:
                        perso.EquipItem(items[nom])
                    perso.hp = s["hp"]
                    player.team.append(perso)
        player.inventory = [items[nom] for nom in d["inventaire"]]

        vague = Vague()
        vague.vague_actuel = d["score"] + 1
        vague.PickEnemies(get_vague_monsters(vague.vague_actuel))
        for s in d["monsters"]:
            for monstre in vague.monsters:
                if monstre.name == s["name"]:
                    monstre.hp = s["hp"]

        self.player = player
        self.vague = vague

    def ShowLeaderboard(self):
        db = self.mongoClient["game_db"]
        docs = db["scores"].find().sort("score", pymongo.DESCENDING).limit(3)
        scores = [ScoreDB(d["player_name"], d["score"]) for d in docs]
        Affichage.display_vue(VueLeaderboard(scores), 1)

    def Exit(self):
        self.mongoClient.close()
        Affichage.display_vue(VueQuitter(), 1)
        exit()


game = Game()
game.LaunchGame()