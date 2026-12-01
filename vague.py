from game_classes import Enemy
from donnees import get_items, get_difficulty_data
from affichage import Affichage
from vues import VueTourJoueur, VueChoixCible, VueInfoTour


class Vague:
    def __init__(self):
        self.vague_actuel = 1
        self.monsters = []

    def PickEnemies(self, vague):
        items = get_items()
        difficulte = get_difficulty_data(self.GetDifficulty())
        if difficulte is None:
            difficulte = get_difficulty_data(10)

        self.monsters = []
        for m in vague:
            dropables = [items[nom] for nom in m["dropable"]]
            hp = int(m["hp"] * difficulte["health_multiplier"])
            attack = int(m["attack"] * difficulte["attack_multiplier"])
            defense = int(m["defense"] * difficulte["defense_multiplier"])
            self.monsters.append(Enemy(m["name"], hp, hp, attack, defense, dropables))

    def PlayVague(self, player):
        while player.IsTeamAlive():
            for perso in player.team:
                vivants = [m for m in self.monsters if m.IsAlive()]
                if len(vivants) == 0:
                    break
                if not perso.IsAlive():
                    continue

                evenement = ""
                while evenement == "":
                    choix = Affichage.display_vue(VueTourJoueur(player.team, perso, self.monsters), 3)
                    if choix == 0:
                        vue = VueChoixCible(player.team, perso, vivants)
                        index = Affichage.display_vue(vue, len(vivants))
                        if index is not None:
                            evenement = perso.PlayTurn([vivants[index]])
                    elif choix == 1:
                        item = player.CheckInventory()
                        if item is not None and player.UseItem(item):
                            evenement = perso.name + " utilise " + item.name
                    elif choix == 2:
                        evenement = perso.name + " passe son tour"
                Affichage.display_vue(VueInfoTour(player.team, evenement, self.monsters), 1)

            vivants = [m for m in self.monsters if m.IsAlive()]
            if len(vivants) == 0:
                break

            for monstre in vivants:
                if player.IsTeamAlive():
                    evenement = monstre.PlayTurn(player.team)
                    Affichage.display_vue(VueInfoTour(player.team, evenement, self.monsters), 1)

        return player.IsTeamAlive()

    def GetDifficulty(self):
        return (self.vague_actuel - 1) // 30 + 1