from typing import List
from game_classes import Character, Item, Consumable, Equipable
from donnees import get_characters
from affichage import Affichage
from vues import VueSelectionEquipe, VueSelectionCibleObjet, VueInventaire

TEAM_SIZE = 3


class Player:
    def __init__(self, name: str):
        self.name: str = name
        self.score: int = 0
        self.team: List[Character] = []
        self.inventory: List[Item] = []

    def CreateTeam(self):
        self.team = []
        while len(self.team) < TEAM_SIZE:
            perso = self.PickCharacter()
            if perso is not None:
                self.team.append(perso)

    def PickCharacter(self):
        disponibles = []
        for perso in get_characters():
            deja_pris = False
            for membre in self.team:
                if membre.name == perso.name:
                    deja_pris = True
            if not deja_pris:
                disponibles.append(perso)

        vue = VueSelectionEquipe(self.team, disponibles)
        index = Affichage.display_vue(vue, len(disponibles))
        if index is None:
            return None
        return disponibles[index]

    def IsTeamAlive(self):
        for perso in self.team:
            if perso.IsAlive():
                return True
        return False

    def CheckInventory(self):
        if len(self.inventory) == 0:
            Affichage.console.print(Affichage.show_error("L'inventaire est vide"))
            return None

        vue = VueInventaire(self.inventory, self.team)
        index = Affichage.display_vue(vue, len(self.inventory))
        if index is None:
            return None
        return self.inventory[index]

    def UseItem(self, item):
        vue = VueSelectionCibleObjet(item, self.team)
        index = Affichage.display_vue(vue, len(self.team))
        if index is None:
            return False
        cible = self.team[index]

        self.inventory.remove(item)

        if isinstance(item, Consumable):
            item.Use(cible)
        elif isinstance(item, Equipable):
            ancien = cible.GetEquipment(item.item_type)
            if ancien is not None:
                cible.UnequipItem(ancien)
                self.inventory.append(ancien)
            cible.EquipItem(item)
        return True