from utils import slow_print, pause, show_art, FIRE, WATER, EARTH, AIR, RESET
import lvl1

levels = [lvl1.run]

inventory = []

def title_screen():
  show_art("art/title.txt", AIR)
  pause()

def main():
  title_screen()
  for level in levels:
    passed = False
    while not passed:
      passed = level(inventory)

if __name__ == "__main__":
  main()