from reqs import *

def tune_wind_pipes():
  pipes = [
    ("First Pipe (Gale)", 7),
    ("Second Pipe (Squall)", 3),
    ("Third Pipe (Zephyr)", 5),
  ]

  for pipe_name, target in pipes:
    slow_print(AIR + f"\n--- {pipe_name} ---" + RESET)
    while True:
      pick = input("Set wind pitch (1-9): ").strip()

      if not (pick.isdigit() and 1 <= int(pick) <= 9):
        slow_print("Choose a number from 1 to 9: ")
        continue

      guess = int(pick)

      if guess == target:
        slow_print(AIR + f"The {pipe_name} settles into a clear, steady hum." + RESET)
        break

      elif guess <= target:
        slow_print("Too low, the wind stalls. Raise the pitch.")
      else:
        slow_print("Too high, the wind shrieks! Ease the pitch.")

  slow_print(AIR + "\nAll the three pipes sing in harmony. The screaming cyclone slows to a breeze." + RESET)

def run(inventory, player):
  slow_print("You climb out of the cavern shaft onto a jagged peak stabbing straight through the clouds.")
  slow_print("Above a ring of floating stone arches, the sky itself is spinning, a violent vortex tearing at the cliffs.")
  slow_print(AIR + "Air: " + RESET + "That's the Skyspring. Whatever the theif ripped out left the wind with nothing to hold onto.")
  slow_print(AIR + "Air: " + RESET + "Three wind pipes ring the peak. Tune them back into harmony before the storm blows off the mountain peak.")
  pause()

  tune_wind_pipes()

  player["mastery"]["air"] += 1
  slow_print(AIR + f"The gale obeys your breath. Air mastery is now {player['mastery']['air']}." + RESET)
  pause()

  slow_print("As the cyclones calms, a razor-winged shape dives out of the clouds, feather spun from pure wind.")
  slow_print(FIRE + "Fire: " + RESET + "Flame eats air, Rowan. Burn through its wings.")
  time.sleep(1)

  while True:
    hawk = make_enemy("Gale Hawk", 70, 10, "air")
    if fight(player, hawk):
      break
    slow_print("A gust slams you back against the cliffside. The hawk circles overhead, waiting for another dive.")
    player["hp"] = player["max_hp"]
  player["hp"] = player["max_hp"]

  slow_print("The Gale Hawk unravels into harmless ribbons of mist and vanishes over the peak.")
  slow_print("At the center of the floating arches hangs a tall figure of woven clouds and fractured silver arms outstretched like a fallen statue.")
  time.sleep(1)
  slow_print(AIR + "Air: " + RESET + "The Tempest Sentinel. It kept the sky in order, before the thief hollowed it out.")
  slow_print(AIR + "Air: " + RESET + "Don't let its speed panic you, Rowan. Breathe and strike clean.")
  pause()

  while True:
    sentinel = make_enemy("Tempest Sentiel", 110, 10, "air")
    if fight(player, sentinel):
      break
    slow_print("A thunderclap knocks you against the stone arch. You force yourself upright.")
    player["hp"] = player["max_hp"]
  player["hp"] = player["max_hp"]

  time.sleep(1)
  slow_print("The Sentinel bows its head, its silver rings folding shut before dissolving into bright morning wind.")
  slow_print("Beneath the central arch, a circle is burned clean into the pale stone.")
  time.sleep(1)

  slow_print("You step into the center of the arch and reach up for the wind.")
  slow_print("It slips right through your fingers, thin and sharp, leaving your chest feeling tight.")
  slow_print(AIR + "Air: " + RESET + "Stop trying to catch it, Rowan")
  slow_print(AIR + "Air: " + RESET + "You grip everything like it is about to be stolen from you.")
  time.sleep(1)
  slow_print("'Because it is,' you say, your voice barely audible over the gusts . 'Everytime I let go, I lose what's left.'")
  slow_print(AIR + "Air: " + RESET + "You cannot hold the sky in a closed fist, Rowan. If you keep your hands shut, nothing new can ever land in them.")
  time.sleep(1)
  slow_print("YOu think of the last nine years.")
  slow_print("Always braced. Always watching the door. Never letting anyone close enough to matter, because anyone who matters can disappear.")
  time.sleep(1)
  slow_print("Slowly you unclench your fists.")
  slow_print("You stop pulling at the storm and simply breathe out.")
  slow_print("A single warm breeze brushes your palm. Then another. Then a clear, rising current spirals up through the arch until the whole Skyspring is humming.")
  slow_print(AIR + "Air: " + RESET + "There. See? You didn't lose it. It came to you.")


  player["mastery"]["air"] += 1
  player.setdefault("sources", []).append("Skyspring")
  slow_print(AIR + f"The Skyspring sings. Air mastery is now {player['mastery']['air']}." + RESET)
  pause()

  slow_print(FIRE + "Fire: " + RESET + "All four sources are restored.")
  slow_print(WATER + "WAter: " + RESET + "All four elements answering as one.")
  slow_print(EARTH + "Earth: " + RESET + "Look below the clouds, the old Temple doors are opening.")
  slow_print(AIR + "Air: " + RESET + "Time to learn what happens when you weave us together, Rowan.")
  pause()
  return True

if __name__ == "__main__":
  test_player = {"name": "Rowan", "hp": 100, "max_hp": 100,
                 "mastery": {"fire": 3, "water": 3, "earth": 3, "air": 1}}
  run([], test_player)