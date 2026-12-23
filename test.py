from utils import slow_print, pause, show_art, FIRE, WATER, EARTH, AIR, RESET
import lvl6

inventory = []
player = {"name": "Rowan", "hp": 100, "max_hp": 100, 
          "mastery": {"fire": 1, "water": 1, "earth": 1, "air": 1}}

lvl6.run(inventory, player)