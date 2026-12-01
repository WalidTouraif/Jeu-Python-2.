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