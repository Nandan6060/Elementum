from reqs import *


def run(inventory, player):
  slow_print("Rowan: How do you know my name?")
  slow_print(f"The figure steps out of the dark lightning with a cold smile. 'We've been watching your every move since you were born.'")
  slow_print("You stumble back. 'What do you mean since I was born?'")
  slow_print("Vexis: Every single move, we knew you were gonna try to stop us since the day you were born, but too bad for you your luck ran out the second you decided that you stood a chance against my master.")
  slow_print("Rowan: Your master? So your one of his pawns?")
  slow_print("Vexis's smile vanishes. 'I am Vexis, my master's right hand man, and the last face you'll ever see.'")
  slow_print("Dark lightning erupts around Vexis's hands as he lunges at you.")

  while not fight(player, make_enemy("Vexis", 140, 13, None)):
    slow_print("Vexis blasts you across the obsidian floor. 'My master has nothing to fear from a child.'")
    slow_print("You grip your sword and force yourself back up.")
    pause()

  slow_print("Vexis staggers back, bleeding dark sparks. 'Enough games!'")
  slow_print("He slams his palm into the swirling black core behind the throne, absorbing the stolen power all at once!")
  slow_print("A shockwave throws you to one knee. The room shakes as Vexis rises, wreathed in black stormlight.")
  time.sleep(1)
  slow_print("In your chest, all four elements stop whispering, and roar as one")
  chorus("WEAVE US TOGETHER, ROWAN. END THIS!")

  player["convergence"] = True
  player["hp"] = player["max_hp"]
  slow_print("*** CONVERGENCE UNLOCKED ***")
  pause()

  while not fight(player, make_enemy("Vexis(Super charged)", 165, 15, None)):
    slow_print("Dark lightning scorches the stone around you, but all four elements flare bright inside your chest.")
    slow_print("Don't hold back, Unleash Convergence")
    pause()

  player["hp"] = player["max_hp"]
  slow_print("Your final weave shatters the black stormlight around Vexis.")
  slow_print("The dark core behind the throne explodes into four brilliant streams of light, shooting through the ceiling and back toward their sources!")
  time.sleep(1)

  slow_print("Vexis crashes to the obsidian floor, powerless. 'Heh... you think this changes anything Rowan?'")
  slow_print("Rowan: Where is your master? Who are they?")
  slow_print("Before Vexis could answer, a cold shadow rises from the cracked throne, and a calm terrifying voice echoes through the hall.")
  time.sleep(1)
  slow_print("???: Well done, Chosen One. You broke my right hand... and proved you're finally ready.")
  slow_print("Rowan: Ready for what?")
  slow_print("???: You will find out soon enough.")
  slow_print("The shadow swallows Vexis in a single blink, leaving the throne room dead silent.")
  pause()

  slow_print(FIRE + "Fire: " + RESET + "All four sources are safe for now.")
  slow_print(WATER + "Water: " + RESET + "Whatever is coming next, Rowan... you're not an apprentice anymore.")
  pause()


  slow_print("===== ELEMENTUM CHAPTER 1 - COMPLETE =====")
  slow_print("Thank you for playing.")
  slow_print("To be continued...")
  pause()

  return True

if __name__ == "__main__":
  test_player = {"name": "Rowan", "hp": 130, "max_hp": 130,
                "mastery": {"fire": 4, "water": 4, "earth": 4, "air": 4}}
  run([], test_player)