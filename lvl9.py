from reqs import *

def run(inventory, player):
  slow_print("You push through the howling mountain pass and step beneath the towering shadow of the thief's stronghold.")
  slow_print("Dark banners snap over the iron gates, and armored elemental guards line the courtyard.")
  time.sleep(1)
  slow_print(EARTH + "Earth: " + RESET + "They'll come at you without stopping, Rowan. They will try to defeat you no matter what.")
  pause()

  waves = [
    ("Cinder Lancer", 80, 11, "fire"),
    ("Tide Stalker", 70, 9, "water"),
    ("Gale Stalker", 75, 10, "air"),
  ]

  for i, (name, hp, atk, elem) in enumerate(waves, start = 1):
    slow_print(f"\n--- THE GAUNTLET WAVE {i}/{len(waves)}: {name} ---")
    while not fight(player, make_enemy(name, hp, atk, elem)):
      slow_print("You stagger back against the courtyard wall, you catch your breath and charge again.")
      pause()

    if i < len(waves):
      player["hp"] = min(player["max_hp"], player["hp"] + 25)
      slow_print(f"You catch a breather (+25 HP -> {player['hp']}/{player['max_hp']})")

  slow_print("The courtyard falls silent. Smoke curls over the flagstones.")
  slow_print("Before the towering obsidian door stands a familiar hooded figure, Vael, gripping a jagged black blade.")
  slow_print("Vael: You aren't taking one step past me.")

  while not fight(player, make_enemy("Vael", 135, 14, "air")):
    slow_print("Vael drives you back with a howling gust of stolen wind, eyes wild. I won't be defeated this time.")
    pause()

  player["hp"] = player["max_hp"]

  slow_print("Vael's dark blade snaps in two. He drops to the stone, breathing hard.")
  slow_print("Vael: No, This can't be. You cannot win, YOU WILL LOSE SOONER OR LATER.")
  slow_print("All four elements pulse warmly through your veins, your strength is fully restored.")
  time.sleep(1)
  slow_print("With a deep rumble, the massive obsidian doors swing open on their own.")
  slow_print("Inside, dark elemental lightning crackles around a figure rising from the throne.")
  slow_print("???: Welcome Chosen One, Or should I call you Rowan?")
  pause()

  return True

if __name__ == "__main__":
  test_player = {"name": "Rowan", "hp": 130, "max_hp": 130,
                "mastery": {"fire": 4, "water": 4, "earth": 4, "air": 4}}
  run([], test_player)