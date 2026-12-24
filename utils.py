import time
import os
import sys
import select

os.system("")

try:
  import msvcrt

  def key_pressed():
    if msvcrt.kbhit():
      msvcrt.getch()
      return True
    return False

except ImportError:
  def key_pressed():
    if select.select([sys.stdin], [], [], 0)[0]:
      sys.stdin.readline()
      return True
    return False

RESET = "\033[0m"
FIRE = "\033[91m"
WATER = "\033[94m"
EARTH = "\033[92m"
AIR = "\033[90m"

BASE = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
CHUNK = 3 if os.environ.get("SSH_CONNECTION") else 1

def slow_print(text, delay=0.03):
  current = delay * CHUNK
  for i in range(0, len(text), CHUNK):
    print(text[i:i + CHUNK], end ="", flush = True)
    if key_pressed():
      current = delay * CHUNK/8
    time.sleep(current)
  print()

def pause():
  input("Press Enter to continue...")

def chorus(text, delay=0.04):
  speakers = [("Fire: ", FIRE), ("Water: ", WATER), ("Earth: ", EARTH), ("Air: ", AIR)]
  for name, color in speakers:
    print(color + name + RESET)
  sys.stdout.write("\033[4A")
  for j, ch in enumerate(text):
    for name, color in speakers:
      col = len(name) + j + 1
      sys.stdout.write("\033[" + str(col) + "G" + color + ch + RESET)
      sys.stdout.write("\033[1B")
    sys.stdout.write("\033[4A")
    sys.stdout.flush()
    time.sleep(delay)
  sys.stdout.write("\033[4B\r")


def show_inventory(inventory):
  if len(inventory) == 0:
    slow_print("Your inventory is empty.")
  else:
    slow_print("You are carrying: ")
    for item in inventory:
      slow_print("- " + item)

def show_art(path, color):
  with open(os.path.join(BASE,path)) as f:
    print(color + f.read() + RESET)

if __name__ == "__main__":
  show_art("art/fire.txt", FIRE)
  show_art("art/water.txt", WATER)
  show_art("art/earth.txt", EARTH)
  show_art("art/air.txt", AIR)

def key_pressed():
  if msvcrt.kbhit():
    return msvcrt.getch() == b" "
  return False
