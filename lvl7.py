from reqs import *

def bridge_ambush(player):
  slow_print("Vael flicks a dark crystal shard onto the bridge, black chains erupt toward your ankles.")
  slow_print("How do you react?")
  slow_print("1. Blast the chains with " + FIRE + "Fire " + RESET + "and " + EARTH + "Earth" + RESET)
  slow_print("2. Leap over the ground with a gust of " + AIR + "Air" + RESET)
  slow_print("3. Stand your ground and brace your sword.")

  choice = input("> ").strip()

  if choice == "1":
    slow_print("Molten stone surges around your boots, melting the siphon chains to slag!")
  elif choice == "2":
    slow_print("Wind snaps beneath your heels, you leap cleanly over the dark trap.")
  else:
    player["hp"] -= 15
    slow_print("The chains bite into your legs and drain your strength. (-15 HP)")
  pause()

def cutscene():
  slow_print("\n--- Meanwhile, In a shadowed hall ---")
  time.sleep(1)
  slow_print("Vael kneels on cold obsidian stone, his sleeve still smoking.")
  slow_print("???: You had one task, Vael. Stall the child. Not hand them the map to the Citadel.")
  slow_print("Vael: They-they wove two elements at once! The prophecy-")
  slow_print("???: Silence")
  slow_print("The air turns freezing cold as dark elemental lightning crackles behind the throne.")
  slow_print("???: Prophecies are just stories written by people Vael.")
  slow_print("???: Let this so called Chosen One chase the map. By the time they break the Convergence lock, It will already be too late.")

def run(inventory, player):
  slow_print("You step out of the Temple of Convergence onto the stone bridge where the four rivers meet.")
  slow_print("A hooded figure stands at the far arch, rolling a glowing black shard between gloved fingers.")
  time.sleep(1)
  slow_print("Vael: So you're The Chosen One, huh?")
  slow_print("Rowan: Tell your master the four sources are restored. You're not taking anything from anyone else.")
  slow_print("Vael grins, drawing a blade glowing with stolen elemental light. 'Let's see how long that lasts.'")
  pause()

  bridge_ambush(player)

  slow_print("Vael's blade erupts in crimson flames.")
  while not fight(player, make_enemy("Vael", 110, 13, "fire")):
    slow_print("Vael laughs as you stagger back. 'Is that all you got? Chosen one.'")
    slow_print("You steady your breath and raise your blade again.")
    pause()

  slow_print("\nVael skids backward across the wet stone, panting.")
  slow_print("Vael: Not bad... \nLet's see how you handle the tide!")
  slow_print("He crushes a blue shard against his sword, black water wraps around the steel.")
  pause()

  while not fight(player, make_enemy("Vael", 115, 14, "water")):
    slow_print("The wave knocks you to one knee, but the four elements surge inside you.")
    slow_print(EARTH + "Earth: " + RESET + "Hold your ground, Rowan. Water breaks against stone.")
    pause()

  player["hp"] = player["max_hp"]

  slow_print("\nYour final strike shatters the sword in Vael's hand.")
  slow_print("Vael drops to one knee, clutching his arm. 'You might have defeated me, child. But the war is yet to come.'")
  slow_print("He hurls a black smoke stone at the bridge when the haze clears, Vael is gone.")
  time.sleep(1)

  slow_print("Lying on the stones where he stood is a rolled parchment sealed with a burned circle.")
  inventory.append("Siphon Map")
  slow_print("You unroll it. Four faded lines trace from the four sources straight to a jagged mountain peak: the Citadel of Convergence.")
  slow_print(WATER + "Water: " + RESET + "That's not the thief's base, its an ancient vault.")
  slow_print(FIRE + "Fire: " + RESET + "The seal on the Citadel gates won't open by force, it's an ancient Convergence lock.")
  slow_print("Rowan: 'Then let's go open it.'")
  pause()
  time.sleep(3)
  cutscene()
  return True

if __name__ == "__main__":
  test_player = {"name": "Rowan", "hp": 120, "max_hp": 120,
                "mastery": {"fire": 4, "water": 4, "earth": 4, "air": 4}}
  run([], test_player)