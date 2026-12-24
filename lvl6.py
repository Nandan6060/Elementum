from reqs import *

def combo_trials():
  trials = [
    (
      "An iron bound seals blocks the altar. Superheat water into a blinding burst to crack it!",
      {"fire", "water"},
      "Scalding Steam",
    ),
    (
      "Dry storm vines choke the pillars. Feed flame into the wind to burn them clean!",
      {"fire", "air"},
      "Firestorm",
    ),
    (
      "A prism of blinding light guards the inner sanctum. Grind dust into a swirling gale to shroud it!",
      {"air", "earth"},
      "Sandstorm",
    ),
    (
      "A jagged stone wall seals the vault. Melt rock with flame to burn right through it!",
      {"fire", "earth"},
      "Magma",
    ),
    (
      "A stone sentinel charges down the aisle. Soak the earth beneath it to trap its feet!",
      {"water", "earth"},
      "Quagmire",
    ),
    (
      "Dark clouds swirl above the fifth pedestal. Spin the water into wind to call down a storm!",
      {"water", "air"},
      "Tempest",
    ),
  ]

  for i, (prompt, needed, combo_name) in enumerate(trials, start=1):
    slow_print(f"\n--- Altar Trial {i}/{len(trials)} ---")
    slow_print(prompt)

    while True:
      raw = input("Weave two elements (e.g. fire water): ").strip().lower()

      chosen = set(raw.split())

      if chosen == needed:
        slow_print(f"The two currents lock together {combo_name} erupts across the altar!")
        break
      else:
        slow_print("The elements clash and fizzle out. Read the altar's clue and try another pair.")

def run(inventory, player):
  slow_print("You descend from the clouds into a quiet valley where four rivers meet.")
  slow_print("At its center stands the Temple of Convergence, its tall doors cracked open for the first time in centuries.")
  time.sleep(1)
  slow_print(FIRE + "Fire: " + RESET + "Separated, we were easy to drain one by one.")
  slow_print(WATER + "Water: " + RESET + "No ordinary mage can bend two elements at once, the currents would tear them apart.")
  slow_print(AIR + "Air: " + RESET + "Only the Chosen One can weave us together as a single force.")
  slow_print(EARTH + "Earth: " + RESET + "Step up to the central altar, Rowan. Prove the prophecy is true.")

  combo_trials()

  slow_print("\nAll six seals shatter in a flash of four colored light.")
  slow_print("The central pedestal rises and from the stone steps a towering construct of fused crystal.")
  slow_print("Temple Gurdian: Knowing how to weave the elements together is one thing, learning how to use them in combat is another.")
  pause()

  while not fight(player, make_enemy("Temple Guardian", 130, 12, None)):
    slow_print("The Guardian lowers its halberd, letting you catch your breath.")
    slow_print("'Again, Chosen One. Use your ability to weave the elements together, don't fight like an apprentice.'")
    pause()

  player["hp"] = player["max_hp"]
  slow_print("\nThe Temple Guardian plants his halberd into the stones and drops onto one knee.")
  slow_print("Temple Guardian: Forgive my doubts, Chosen one. The Convergence is yours to command.")
  slow_print("He bows his head in respect and steps aside as the four altars ignite in harmony.")
  pause()

  slow_print("A beam from each altar converges on your chest, the temple itself recognizes you.")
  for elem in player["mastery"]:
    player["mastery"][elem] += 1

  player["max_hp"] += 20
  player["hp"] = player["max_hp"]

  inventory.append("Convergence Crest")
  slow_print("All four elements rise to mastery 4, and your Max HP increases by 20!")
  time.sleep(1)

  slow_print(AIR + "Air: " + RESET + "Rowan... something dark just crossed the valley bridge.")
  slow_print(FIRE + "Fire: " + RESET + "One of the thief's agent tracked you here")
  slow_print("Rowan: Good. Let them come, I'm done running.")
  pause()
  return True

if __name__ == "__main__":
  test_player = {"name": "Rowan", "hp": 100, "max_hp": 100,
                "mastery": {"fire": 3, "water": 3, "earth": 3, "air": 3}}
  run([], test_player)