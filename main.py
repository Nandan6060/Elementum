from utils import slow_print, pause, show_art, FIRE, WATER, EARTH, AIR, RESET
import lvl1
import lvl2
import lvl3
import lvl4
import lvl5
import lvl6
import lvl7
import lvl8
import lvl9
import lvl10

levels = [lvl1.run, lvl2.run, lvl3.run, lvl4.run, lvl5.run, lvl6.run, lvl7.run, lvl8.run, lvl9.run, lvl10.run]

inventory = []

player = {"name": "Rowan", "hp": 100, "max_hp": 100,
          "mastery": {"fire": 1, "water": 1, "earth": 1, "air": 1}}

def title_screen():
  show_art("art/title.txt", AIR)
  pause()

def main():
  title_screen()
  for level in levels:
    passed = False
    while not passed:
      player["hp"] = player["max_hp"]
      passed = level(inventory, player)

if __name__ == "__main__":
  main()