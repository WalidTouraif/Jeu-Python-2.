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

EnemyList = [
	MonsterDB(name="Goblin", hp=50, defense=5, attack=10, dropable=[ItemList[0], ItemList[1]]),
	MonsterDB(name="Orc", hp=120, defense=8, attack=20, dropable=[ItemList[1], ItemList[2]]),
	MonsterDB(name="Dragon", hp=300, defense=20, attack=35, dropable=[ItemList[2], ItemList[8], ItemList[11]]),
	MonsterDB(name="Zombie", hp=70, defense=6, attack=12, dropable=[ItemList[0], ItemList[2]]),
	MonsterDB(name="Troll", hp=200, defense=15, attack=25, dropable=[ItemList[1], ItemList[4]]),
	MonsterDB(name="Spectre", hp=100, defense=10, attack=18, dropable=[ItemList[3], ItemList[9]]),
	MonsterDB(name="Golem", hp=250, defense=25, attack=30, dropable=[ItemList[4], ItemList[7]]),
	MonsterDB(name="Vampire", hp=150, defense=12, attack=22, dropable=[ItemList[5], ItemList[6]]),
	MonsterDB(name="Loup-Garou", hp=180, defense=18, attack=28, dropable=[ItemList[6], ItemList[10]]),
	MonsterDB(name="Squelette", hp=90, defense=7, attack=15, dropable=[ItemList[0], ItemList[1]]),
	MonsterDB(name="Araignée géante", hp=80, defense=6, attack=14, dropable=[ItemList[0], ItemList[15]]),
	MonsterDB(name="Minotaure", hp=220, defense=16, attack=27, dropable=[ItemList[14], ItemList[12]]),
	MonsterDB(name="Liche", hp=200, defense=14, attack=32, dropable=[ItemList[13], ItemList[17]]),
	MonsterDB(name="Hydre", hp=280, defense=19, attack=33, dropable=[ItemList[16], ItemList[8]]),
	MonsterDB(name="Gargouille", hp=160, defense=22, attack=20, dropable=[ItemList[4], ItemList[15]]),
]

VagueList = [
	VagueDB(start_number=1, end_number=5, monsters=[EnemyList[0], EnemyList[1]]),
	VagueDB(start_number=6, end_number=10, monsters=[EnemyList[3], EnemyList[9]]),
	VagueDB(start_number=11, end_number=15, monsters=[EnemyList[4], EnemyList[5]]),
	VagueDB(start_number=16, end_number=20, monsters=[EnemyList[6], EnemyList[7]]),
	VagueDB(start_number=21, end_number=25, monsters=[EnemyList[8]]),
	VagueDB(start_number=26, end_number=30, monsters=[EnemyList[2]]),
]


DifficultyList = [
	Difficulty(lap=1, health_multiplier=1.0, attack_multiplier=1.0, defense_multiplier=1.0, item_multiplier=1.0),
	Difficulty(lap=2, health_multiplier=1.2, attack_multiplier=1.1, defense_multiplier=1.1, item_multiplier=1.0),
	Difficulty(lap=3, health_multiplier=1.5, attack_multiplier=1.3, defense_multiplier=1.2, item_multiplier=1.0),
	Difficulty(lap=4, health_multiplier=1.8, attack_multiplier=1.5, defense_multiplier=1.35, item_multiplier=1.1),
	Difficulty(lap=5, health_multiplier=2.2, attack_multiplier=1.8, defense_multiplier=1.5, item_multiplier=1.2),
	Difficulty(lap=6, health_multiplier=2.7, attack_multiplier=2.1, defense_multiplier=1.7, item_multiplier=1.3),
	Difficulty(lap=7, health_multiplier=3.3, attack_multiplier=2.5, defense_multiplier=1.9, item_multiplier=1.4),
	Difficulty(lap=8, health_multiplier=4.0, attack_multiplier=3.0, defense_multiplier=2.2, item_multiplier=1.5),
	Difficulty(lap=9, health_multiplier=5.0, attack_multiplier=3.6, defense_multiplier=2.5, item_multiplier=1.6),
	Difficulty(lap=10, health_multiplier=6.0, attack_multiplier=4.2, defense_multiplier=2.8, item_multiplier=1.8),
]

ScoresList = [
	ScoreDB(player_name="Player1", score=100),
	ScoreDB(player_name="Player2", score=200),
	ScoreDB(player_name="Player3", score=150),
]



