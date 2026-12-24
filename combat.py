import random
from utils import slow_print, pause, FIRE, WATER, EARTH, AIR, RESET
from elements import get_multiplier

COLORS = {"fire": FIRE, "water": WATER, "earth": EARTH, "air": AIR}
NAMES = ["fire", "water", "earth", "air"]

COMBOS = [
  ("Firestorm", ("fire", "air"), "damage", 25),
  ("Scalding Steam", ("fire", "water"), "stun", 0),
  ("Magma", ("fire", "earth"), "burn", 3),
  ("Tempest", ("water", "air"), "damage", 20),
  ("Quagmire", ("water", "earth"), "stun", 0),
  ("Sandstorm", ("air", "earth"), "weaken", 3),
]
COMBO_COOLDOWN = 3

def make_enemy(name, hp, attack, element=None):
  return {"name": name, "hp": hp, "max_hp": hp, "attack": attack, "element": element,
          "stun": 0, "burn": 0, "weaken": 0}

def bar(hp, max_hp, width=20):
  filled = max(0, hp) * width // max_hp
  return "[" + "#" * filled + "-" * (width - filled) + "]"

def show_status(player, enemy):
  print()
  print(f"{enemy['name']:<12} {bar(enemy['hp'], enemy['max_hp'])} {max(0, enemy['hp'])}")
  print(f"{player['name']:<12} {bar(player['hp'], player['max_hp'])} {max(0, player['hp'])}")
  print()

def combos_unlocked(player):
  return all(player["mastery"][n] >= 3 for n in NAMES)

def cast_element(player, enemy, name):
  mastery = player["mastery"][name]
  backfire_chance = max(0, 50 - 10 * mastery)
  if random.randint(1, 100) <= backfire_chance:
    player["hp"] -= 6
    slow_print(COLORS[name] + "The power slips out of your control and lashes back at you! (-6 HP)" + RESET)
    return
  multiplier = get_multiplier(name, enemy["element"])
  damage = int((8 + 4 * mastery) * multiplier)
  enemy["hp"] -= damage
  slow_print(COLORS[name] + f"You unleash {name}! {damage} damage." + RESET)
  if multiplier > 1:
    slow_print("It's very effective!")
  elif multiplier < 1:
    slow_print("It barely scratches it...")

def combo_attack(player, enemy):
  for i, (name, elems, effect, amount) in enumerate(COMBOS, start=1):
    a, b = elems
    print(f"{i}. {COLORS[a]}{a.capitalize()}{RESET} + {COLORS[b]}{b.capitalize()}{RESET} = {name}")
  pick = input("> ").strip()
  if pick not in [str(i) for i in range(1, len(COMBOS) + 1)]:
    slow_print("Your focus slips, and the moment passes.")
    return False
  name, (a, b), effect, amount = COMBOS[int(pick) - 1]
  slow_print(f"You weave {a} and {b} together... {name}!")
  if effect == "damage":
    enemy["hp"] -= amount
    slow_print(f"{amount} damage!")
  elif effect == "stun":
    enemy["stun"] = 1
    slow_print(f"The {enemy['name']} is stunned and will miss its next turn!")
  elif effect == "burn":
    enemy["burn"] = amount
    slow_print(f"The {enemy['name']} is burning!")
  elif effect == "weaken":
    enemy["weaken"] = amount
    slow_print(f"The {enemy['name']} is blinded. Its attacks will be weaker for a while!")
  return True

def fight(player, enemy):
  slow_print(f"A {enemy['name']} blocks your way!")
  combo_cooldown = 0
  convergence_used = False
  while player["hp"] > 0 and enemy["hp"] > 0:
    show_status(player, enemy)

    options = []
    for name in NAMES:
      options.append((f"{COLORS[name]}{name.capitalize()}{RESET} (mastery {player['mastery'][name]})", name))
    if combos_unlocked(player):
      if combo_cooldown > 0:
        options.append((f"Combo (ready in {combo_cooldown})", "combo"))
      else:
        options.append(("Combo", "combo"))
    if player.get("convergence") and not convergence_used:
      options.append((f"{FIRE}Con{WATER}ver{EARTH}gen{AIR}ce{RESET} (Ultimate - 1x)", "convergence"))
    options.append(("Sword", "sword"))
    options.append(("Defend", "defend"))

    for i, (label, key) in enumerate(options, start=1):
      print(f"{i}. {label}")
    choice = input("> ").strip()

    action = None
    if choice.isdigit() and 1 <= int(choice) <= len(options):
      action = options[int(choice) - 1][1]

    defending = False
    used_combo = False
    if action in NAMES:
      cast_element(player, enemy, action)
    elif action == "combo":
      if combo_cooldown > 0:
        slow_print("Your power is still recovering. You lose your turn.")
      elif combo_attack(player, enemy):
        combo_cooldown = COMBO_COOLDOWN
        used_combo = True
    elif action == "convergence":
      convergence_used = True
      damage = 45
      enemy["hp"] -= damage
      enemy["stun"] = 1
      slow_print(f"{FIRE}Fire{RESET}, {WATER}Water{RESET}, {EARTH}Earth{RESET}, and {AIR}Air{RESET} spiral together—CONVERGENCE!")
      slow_print(f"Pure white light slams the {enemy['name']} for {damage} damage and stuns it!")
    elif action == "sword":
      damage = 10 + random.randint(0, 3)
      enemy["hp"] -= damage
      slow_print(f"You strike the {enemy['name']} for {damage}.")
    elif action == "defend":
      defending = True
      slow_print("You raise your sword and brace yourself.")
    else:
      slow_print("You hesitate, and lose your turn.")

    if combo_cooldown > 0 and not used_combo:
      combo_cooldown -= 1
    if enemy["hp"] <= 0:
      break
    if enemy["burn"] > 0:
      enemy["hp"] -= 5
      enemy["burn"] -= 1
      slow_print(f"The {enemy['name']} burns for 5.")
      if enemy["hp"] <= 0:
        break
    if enemy["stun"] > 0:
      enemy["stun"] -= 1
      slow_print(f"The {enemy['name']} is stunned and can't move!")
      continue
    damage = enemy["attack"] + random.randint(-2, 2)
    if enemy["weaken"] > 0:
      damage = damage // 2
      enemy["weaken"] -= 1
    if defending:
      damage = damage // 2
    player["hp"] -= damage
    slow_print(f"The {enemy['name']} hits you for {damage}.")
  if player["hp"] <= 0:
    slow_print("Your legs give out. Everything goes dark...")
    pause()
    player["hp"] = player["max_hp"]
    return False
  slow_print(f"The {enemy['name']} falls.")
  return True

if __name__ == "__main__":
  test_player = {"name": "Rowan", "hp": 100, "max_hp": 100,
                 "mastery": {"fire": 3, "water": 3, "earth": 3, "air": 3},
                 "convergence": True}
  fight(test_player, make_enemy("Goblin", 80, 6))