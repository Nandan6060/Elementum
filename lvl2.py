from reqs import *

def run(inventory, player):
  slow_print("The stone door shuts behind you.")
  slow_print("The air here is dry and smells of cold ash. Ahead, a narrow ridge winds up the side of a silent volcano.")
  slow_print("Halfway up the path, a low growl echoes from the rocks. Something charred and fast leaps out of the soot.")
  time.sleep(1)

  while True:
    hound = make_enemy("Cinder Hound", 40, 6, "fire")
    if fight(player, hound):
      break
    slow_print("You scramble to get up, catching your breath. The hound snaps again.")
    player["hp"] = player["max_hp"]
  player["hp"] = player["max_hp"]

  slow_print("The Cinder Hound crumbles into cold embers. Your palms are still tingling from the fight.")
  slow_print("Up ahead, four dark iron braziers stand in a circle around a sealed obsidian gate.")
  pause()

  
  slow_print("Carved into the obsidian gate are four lines:")
  slow_print("  'The spark breaks the dark.'")
  slow_print("  'The flame rises to claim the sky.'")
  slow_print("  'Embers hold the dying warmth.'")
  slow_print("  'Only ash remains.'")
  pause()

  braziers = ["ember", "spark", "flame", "ash"]
  order = ["spark", "flame", "ember", "ash"]
  lit = []

  while len(lit) < len(order):
    print(f"\nLit so far: {lit}")
    for i, name in enumerate(braziers, start=1):
      print(f"{i}. {name.capitalize()}")
    pick = input("Which brazier do you light?\n").strip()

    if pick not in ["1", "2", "3", "4"]:
      slow_print("Choose 1, 2, 3, 4.")
      continue

    chosen = braziers[int(pick) - 1]

    if chosen == order[len(lit)]:
      lit.append(chosen)
      slow_print(FIRE + f"You steady your breathing. A clean flame catches on the {chosen} brazier." + RESET)
    else:
      lit = []
      slow_print(FIRE + "Your fire flares too wild! A shockwave snuffs out every brazier." + RESET)
      slow_print("You shake out your hand and start again.")
  

  slow_print("The fourth brazier catches. For the first time, the flame doesn't fight your hand.")
  slow_print("A deep groan rolls through the stone as the obsidian gate grinds open.")
  slow_print("Beyond it waits the hollow heart of the volcano, and something massive stirring in the dark.")
  time.sleep(1)
  
  slow_print("You step through the gate.")
  slow_print("The tunnel opens into a hollow heart of the volcano, a cavern so vast that the far wall is lost in shadow.")
  slow_print("A stone bridge crosses a lake of black, cooled lava. At its end, a huge figure of molten rock sits slumped over a stone basin, as if guarding it.")
  time.sleep(1)
  slow_print(FIRE + "Fire: " + RESET + "The Warden. It was built to keep the Hearthfire safe.")
  slow_print(FIRE + "Fire: " + RESET + "Whatever drained this place has twisted it. I'm sorry boy. It no longer knows a friend when it sees one.")
  slow_print(FIRE + "Fire: " + RESET + "It is made of fire child. You know what to do.")
  pause()

  slow_print("The figure lifts it head. Its eyes are two cracks of white heat.")
  while True:
    warden = make_enemy("Magma Warden", 90, 9, "fire")
    if fight(player, warden):
      break
    slow_print("You come to, aching, at the end of the bridge. The Warden hasn't moved.")
    player["hp"] = player["max_hp"]
  player["hp"] = player["max_hp"]

  time.sleep(1)
  slow_print("The Warden's glow fades. It sinks to its knees, and the stone of its body cools, cracks, and falls away.")
  slow_print("For a moment, you could swear it looked relieved.")
  time.sleep(1)
  slow_print("Behind it lies the basin, wide as a house, filled with cold gray ash.")
  slow_print("This is the Hearthfire.")
  time.sleep(0.5)
  slow_print("In the wall behind the basin, a circle is burned clean into the rock, as if something was scooped out of it.")
  slow_print(FIRE + "Fire: " + RESET + "This is where I was taken. Right here.")
  pause()

  slow_print("You kneel and press both hands into the ash.")
  slow_print("Heat gathers in your palm. For a moment, it fights you.")
  slow_print(FIRE + "Fire: " + RESET + "Stop. You're feeding it rage, Rowan. Rage is not the only fuel for fire.")
  slow_print(FIRE + "Fire: " + RESET + "Fire is not only anger. It is also the hearth. Warmth. Home.")
  slow_print(FIRE + "Fire: " + RESET + "Remember something that made you happy. Hold on to it.")
  time.sleep(1)
  slow_print("'I don't have anything like that,' you say. 'Everything I had burned.'")
  slow_print(FIRE + "Fire: " + RESET + "Not everything. Look again.")
  pause()

  slow_print("You close your eyes.")
  slow_print("At first there is only smoke. Then, faintly, a sound: boots on the stairs, and your father telling a joke so bad you laugh before he reaches the end.")
  slow_print("Your mother humming over the stove, and the smell of woodsmoke in her hair.")
  slow_print("A window at the top of the stairs, and a light that always shone through it.")
  time.sleep(1)
  slow_print("It hurts. It hurts more than the fire ever did.")
  slow_print(FIRE + "Fire: " + RESET + "I know. Hold it anyway.")
  time.sleep(1)
  slow_print("You hold it.")
  slow_print("The heat in your hand changes. The sparks settle into a steady glow, like a hand held open instead of a fist.")
  slow_print("A single flame rises from the ash. It is small, but it is alive.")
  slow_print(FIRE + "Fire: " + RESET + "There. That is what I was made to be.")
  slow_print(FIRE + "Fire: " + RESET + "I can feel it. Not all of it, but enough.")

  player["mastery"]["fire"] += 2
  player.setdefault("sources", []).append("Hearthfire")
  slow_print(FIRE + f"The Hearthfire is lit. Your control over fire now sharpens! Fire mastery is now {player['mastery']['fire']}." + RESET)
  pause()
  slow_print(FIRE + "Fire: " + RESET + "Three sources remain.")
  slow_print(WATER + "Water: " + RESET + "The sea has stopped moving. Follow the cold.")
  time.sleep(1)
  slow_print("Behind the basin, a passage opens in the rock. A faint smell of salt drifts out of it.")
  slow_print("You follow it out of the mountain.")
  pause()
  return True