from reqs import *

def convergence_lock():
  slow_print("Three concentric rings glow on the obsidian gate.")
  slow_print("Engraved above them: 'No ordinary mage can break the Convergence lock'")

  slow_print("\n[Outer Ring] 'Opposites collide into blinding vapor.'")
  while True:
    raw = input("Weave two elements: ").strip().lower().replace(","," ")
    if set(raw.split()) == {"fire", "water"}:
      slow_print("Scalding Steam hisses into the grooves, the Outer Ring unlock!")
      break
    slow_print("The Outer Ring rejects the weave. Try again.")

  slow_print("\n[Middle Ring] 'Wind grinds stone into a blinding gale.'")
  while True:
    raw = input("Weave two elements: ").strip().lower().replace(","," ")
    if set(raw.split()) == {"earth", "air"}:
      slow_print("A Sandstorm swirls across the iron seal, The Middle Ring unlocks!")
      break
    slow_print("The Middle Ring rejects the weave. Try again.")

  slow_print("\n[Core Ring] 'Bind all four at once. Weave them in the order you restored them.'")
  core_order = ["fire", "water", "earth", "air"]
  while True:
    raw = input("Weave all 4 elements in order: ").strip().lower().replace(",", " ")
    if raw.split() == core_order:
      slow_print("All four currents fuse into pure white light, The Convergence Lock shatters.")
      break
    slow_print("All four currents twist out of harmony. Remember Fire > Water > Earth > Air")

  pause()

def run(inventory, player):
  slow_print("Following the Siphon Map, you climb the jagged mountain peak through freezing wind.")
  slow_print("Towering obsidian gates block the summit, sealed by three glowing elemental rings.")
  time.sleep(1)
  slow_print(EARTH + "Earth: " + RESET + "This vault is older than the temples. Brute force won't budge it.")
  slow_print(AIR + "Air: " + RESET + "It was built only for The Chosen One, only a weave by The Chosen One can break it.")
  pause()

  convergence_lock()

  slow_print("The towering obsidian gates groan and swing inward, spilling ancient blue light across the snow.")
  slow_print("Before you can take three steps inside, the floor trembles, a massive structure of carved basalt tears itself free from the wall.")
  slow_print("OBSIDIAN SENTINEL: THE VAULT IS SEALED BY THE OATH OF THE FIRST CHOSEN ONE. PROVE YOUR WORTH, CHOSEN ONE")

  while not fight(player, make_enemy("Obsidian Sentinel", 130, 13, "earth")):
    slow_print("The Sentinel's stone fist drives you back to the threshold.")
    pause()
  player["hp"] = player["max_hp"]

  slow_print("Cracks of pale light race across the Obsidian Sentinel.")
  slow_print("It lowers its stone fists, bows once, and steps back into the alcove, clearing the path to the inner vault.")
  pause()

  slow_print("Inside the vault stands a single pedestal holding a crystal that pulses with all four colors.")
  slow_print("As you lift it, four thin threads of light shoot out of the crystal, pointing far beyond the mountains.")
  time.sleep(1)

  inventory.append("Wayfinder Crystal")
  player["max_hp"] += 10
  player["hp"] = player["max_hp"]

  slow_print(WATER + "Water: " + RESET + "The crystal is pointing toward the stolen currents, it's leading straight to the thief's base.")
  slow_print(FIRE + "Fire: " + RESET + "The road to his base will be crawling with guards.")
  slow_print("Rowan: Then we push straight through them.")
  slow_print("(Received: Wayfinder Crystal | Max HP +10!)")
  pause()
  slow_print("You step out of the Temple, holding the Wayfinder Crystal high.")
  slow_print("Its four colored thread stretch across the black horizon toward a jagged fortress hidden in the storm.")
  slow_print(AIR + "Air: " + RESET + "I feel the thief's guards, their close Rowan. Stay sharp")
  pause()
  return True


if __name__ == "__main__":
  test_player = {"name": "Rowan", "hp": 120, "max_hp": 120,
                "mastery": {"fire": 4, "water": 4, "earth": 4, "air": 4}}
  run([], test_player)