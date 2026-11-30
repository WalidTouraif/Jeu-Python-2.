from typing import List
from game_classes import Character, Item, Consumable, Equipable
from donnees import get_characters
from affichage import Affichage
from vues import VueSelectionEquipe, VueSelectionCibleObjet, VueInventaire


class Player:
    def __init__(self, name: str):
        self.name: str = name
        self.score: int = 0
        self.team: List[Character] = []
        self.inventory: List[Item] = []