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