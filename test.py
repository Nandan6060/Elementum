from utils import slow_print, pause, show_art, FIRE, WATER, EARTH, AIR, RESET
import lvl3

inventory = []
player = {"name": "Rowan", "hp": 100, "max_hp": 100, 
          "mastery": {"fire": 1, "water": 1, "earth": 1, "air": 1}}

lvl3.run(inventory, player)