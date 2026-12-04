import os
import sqlite3
from model import CharacterDB, MonsterDB, ScoreDB, Item, VagueDB, Difficulty, Rarity

CharacterList = [
	CharacterDB(name="Guerrier", hp=100, defense=10, attack=15),
	CharacterDB(name="Mage", hp=80, defense=5, attack=20),
	CharacterDB(name="Archer", hp=90, defense=7, attack=18),
	CharacterDB(name="Voleur", hp=85, defense=8, attack=22),
	CharacterDB(name="Paladin", hp=110, defense=12, attack=14),
	CharacterDB(name="Sorcier", hp=70, defense=3, attack=25),
	CharacterDB(name="Chevalier", hp=120, defense=15, attack=17),
	CharacterDB(name="Moine", hp=95, defense=9, attack=19),
	CharacterDB(name="Berserker", hp=105, defense=6, attack=23),
	CharacterDB(name="Chasseur", hp=100, defense=11, attack=16),
	CharacterDB(name="Druide", hp=90, defense=8, attack=18),
	CharacterDB(name="Nécromancien", hp=75, defense=4, attack=24),
	CharacterDB(name="Barde", hp=85, defense=6, attack=15),
	CharacterDB(name="Samouraï", hp=100, defense=10, attack=21),
	CharacterDB(name="Templier", hp=115, defense=14, attack=16),
]

RarityList = [
	Rarity(name="commune", drop_rate=0.7),
	Rarity(name="rare", drop_rate=0.25),
	Rarity(name="épique", drop_rate=0.04),
	Rarity(name="légendaire", drop_rate=0.01),
]

ItemList = [
	Item("Potion de soin", "consommable", "commune", {"hp": 50}, True),
	Item("Épée en fer rouillée", "arme", "commune", {"attack": 5}, False),
	Item("Bouclier en bois", "armure", "commune", {"defense": 3}, False),
	Item("Anneau magique", "accessoire", "rare", {"attack": 10, "defense": 5}, False),
	Item("Bouclier en acier", "armure", "rare", {"defense": 10}, False),
	Item("Arc long", "arme", "rare", {"attack": 12}, False),
	Item("Dague empoisonnée", "arme", "épique", {"attack": 20}, False),
	Item("Bouclier en mithril", "armure", "épique", {"defense": 20}, False),
	Item("Excalibur", "arme", "légendaire", {"attack": 150, "defense": -50}, False),
	Item("Cape d'invisibilité", "armure", "épique", {"defense": 20}, False),
	Item("Bottes de vitesse", "armure", "rare", {"defense": 5, "attack": 5}, False),
	Item("Lame Vorpaline", "arme", "légendaire", {"attack": 200, "defense": -500}, False),
	Item("Grande potion de soin", "consommable", "rare", {"hp": 150}, True),
	Item("Élixir de force", "consommable", "rare", {"attack": 10}, True),
	Item("Hache de guerre", "arme", "rare", {"attack": 15}, False),
	Item("Casque en fer", "armure", "commune", {"defense": 4}, False),
	Item("Amulette du dragon", "accessoire", "épique", {"attack": 15, "defense": 15}, False),
	Item("Bâton de l'archimage", "arme", "légendaire", {"attack": 120, "hp": 50}, False),
]




