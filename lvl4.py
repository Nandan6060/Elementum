from reqs import *

def seismic_root_puzzle(player):
  stability = 100
  depths = [
      {
        "depth": "10m (Upper Shelf)",
        "clue": "LEFT echoes hollow. CENTER rings deep and solid. RIGHT crumbles with loose shale.",
        "answer": "center",
      },
      {
        "depth": "25m (Fault Seam)",
        "clue": "LEFT feels firm and steady. CENTER hisses with trapped air. RIGHT vibrates loosely.",
        "answer": "left", 
      },
      {
        "depth": "45m (Fracture Zone)",
        "clue": "LEFT drops into a void. CENTER groans under cracks. RIGHT holds dense graite.",
        "answer": "right",
      },
      {
        "depth": "70m (Bedrock Core)",
        "clue": "LEFT shifts like gravel. CENTER hums with pure bedrock. RIGHT snaps under pressure.",
        "answer": "center",
      }, 
  ]

  for i, stage in enumerate(depths, start = 1):
    while True:
      print(EARTH + f"\n[Depth {i}/4: {stage['depth']} | Cavern Stability: {stability}%]" + RESET)
      slow_print(stage["clue"])

      choice = input("Anchor tendril (left / center / right); ").strip().lower()

      if choice not in ("left", "right", "center"):
        slow_print("Pick left, center or right.")
        continue

      if choice == stage["answer"]:
        slow_print(EARTH + f"CRACK-LOCK! Tendril {i}/4 anchored into solid bedrock!" + RESET)
        break
      else:
        stability -= 25
        player["hp"] = max(1, player["hp"] - 5)
        slow_print("HOLLOW POCKET! The cavern shudders, falling stone clips you for 5 damage.")

        if stability <= 0:
          slow_print(EARTH + "Earth: " + RESET + "Hold! I'll brace the ceiling, focus and listen to the stone.")
          stability = 50

  slow_print(EARTH + "\nAll four tendrils locked! The floor stops trembling beneath you." + RESET)
  return stability

def run(inventory, player):
  slow_print("The tunnel opens into a massive subterranen chamber.")
  slow_print("As its center hangs The Root, a colossal tree of petrified stone, its glowing amber tendrils ripped free from the cavern floor.")
  slow_print("Without its root anchored, the entire mountain groans overhead as loose rock showers down.")
  slow_print(EARTH + "Earth: " + RESET + "The thief tore my roots out of the bedrock. Anchor them back in, or this mountain buries us both.")
  slow_print(EARTH + "Earth: " + RESET + "The floor is full of hollow fault pockets. Drive a tendril into the wrong spot and the cavern will shake.")
  slow_print(EARTH + "Earth: " + RESET + "Listen to the stone, Rowan. Find the solid bedrock and lock The Root down.")
  pause()

  seismic_root_puzzle(player)

  player["mastery"]["earth"] += 1
  slow_print(EARTH  + f"The roots hold. Your control over earth strengths! Earth mastery is now {player['mastery']['earth']}." + RESET)
  pause()

  slow_print("From the cracked cavern wall, jagged slabs of shale grind together and pull themselves upright into a prowling beast.")
  slow_print(AIR + "Air: " + RESET + "Wind cuts stone, Rowan. Remember that.")
  pause()

  stalker = make_enemy("Shale Stalker", 70, 9, "earth")

  while True:
    if fight(player, stalker):
      break
    slow_print("You hit the cavern floor hard, dust stinging your eyes. The stalker circels back.")
    player["hp"] = player["max_hp"]
    stalker = make_enemy("Shale Stalker", 70, 9, "earth")
  player["hp"] = player["max_hp"]

  slow_print("The Shale Stalker shatters into gravel, scattering across the stone floor.")
  slow_print("Ahead, beneath the tangled arches of The Root, a towering figure of moss veined basalt steps forward.")
  slow_print("Amber cracks pusle across its chest where its core was hollowed out.")
  time.sleep(1)
  slow_print(EARTH + "Earth: " + RESET + "The Root Warden. It held this mountain upright before the theif stole its core.")
  slow_print(EARTH + "Earth: " + RESET + "Stand your ground, Rowan. Do not let it move you.")

  while True:
    warden = make_enemy("Root Warden", 95, 12, "earth")
    if fight(player, warden):
      break
    slow_print("The Warden's slam sends you skidding across the bedrock. You push yourself back up.")
    player["hp"] = player["max_hp"]
  player["hp"] = player["max_hp"]

  time.sleep(1)
  slow_print("The Root Warden lowers its massive stone fists and kneels, its fractured armor settling into stillness.")
  slow_print("At the base of The Root's trunk, a circle is burned clean into the bedrock, the exact same mark as the volcano and the Well.")
  time.sleep(1)

  slow_print("You press both palms flat against the cold stone trunk.")
  slow_print(EARTH + "Earth: " + RESET + "You've been running since that night, Rowan. Moving so fast nothing could catch you.")
  slow_print(EARTH + "Earth: " + RESET + "Earth does not run. It endures. Plant your feet.")
  time.sleep(1.5)
  slow_print("You breathe out and stop fighting the weight. Warm amber light surges down through the four anchored tendrils, locking the mountain back into palce.")
  pause()

  player["mastery"]["earth"] += 1
  player.setdefault("sources", []).append("The Root")
  slow_print(EARTH + f"The Root stands firm. Earth mastery is now {player['mastery']['earth']}." + RESET)
  time.sleep(1)

  slow_print(EARTH + "Earth: " + RESET + "Three sources restored. One left.")
  slow_print(AIR + "Air: " + RESET + "The SkySpring is high above the clouds, and the wind up there is tearing itself apart. Ready to climb, Rowan?")
  slow_print("A narrow slit of daylight pierces the cavern ceiling, carrying the cold rush of mountian wind.")
  pause()
  return True

if __name__ == "__main__":
  test_player = {"name": "Rowan", "hp": 100, "max_hp": 100,
                 "mastery": {"fire": 2, "water": 2, "earth": 1, "air": 1}}
  run([], test_player)