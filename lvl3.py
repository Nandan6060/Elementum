from reqs import *

def run(inventory, player):
  slow_print("The path ends at the edge of the sea.")
  slow_print("The water stands still, gray and heavy, with every wave frozen mid-crest, like a thousand glass hands reaching for the sky.")
  slow_print("There is no sound. No gulls. No wind. Not even the smell of salt.")
  time.sleep(1)
  slow_print(WATER + "Water: " + RESET + "It has been like this for years, Rowan. The tide forgot how to turn.")
  pause()

  slow_print("A stone platform juts out over the frozen water. Set into its floor is a grid of nine stone gates, three by three, each wired to a channel in the deep.")
  slow_print("Some gates stand open, and a thread of water shines in them. Others are shut tight.")
  slow_print("Around the rim, an inscription: 'Nothing in the sea moves alone. Every gate needs to be open for the tide to turn again.'")
  time.sleep(1)

  gates = [
    [True, False, True],
    [True, False, False],
    [False, False, True]
  ]
  moves = 0
  while not all(all(row) for row in gates):
    print()
    for r in range(3):
      left = "   " + "  ".join("~" if gates[r][c] else "#" for c in range(3))
      right = "      " + "  ".join(str(r * 3 + c + 1) for c in range (3))
      print(left + right)
    print("   (~ open, # shut)")
    pick = input("Which gate do you pull? (1-9) > ").strip()

    if not pick.isdigit() or not 1 <= int(pick) <= 9:
      slow_print("Choose a gate from 1 to 9.\n")
      continue

    r, c = divmod(int(pick) - 1,3)
    for dr, dc in [(0,0), (1,0), (-1,0), (0,1), (0,-1)]:
      rr, cc = r + dr, c + dc
      if 0 <= rr < 3 and 0 <= cc < 3:
        gates[rr][cc] = not gates[rr][cc]

    moves +=1
    if moves == 8:
      slow_print(WATER + "Water: " + RESET + "Every gate pulls on its neighbour, Rowan. Not only the one you touch.")
    elif moves == 16:
      slow_print(WATER + "Water: " + RESET + "Pull a gate twice and it is as if you never touched it. You need each one only once, or not at all.")

  slow_print("The last gate slides open.")
  slow_print("For a heartbeat, nothing happens.")
  time.sleep(1)
  slow_print("Then the water in the channels shiver. A ripple crosses the grid, and the whole sea shudders.")
  slow_print("The frozen waves crash down, one after another, rolling out to the horizon with a roar you feel in your ribs.")
  player["mastery"]["water"] += 1
  slow_print(WATER + f"The tide turns. Your control over water sharpens! Water mastery is now {player['mastery']['water']}." + RESET)
  pause()

  slow_print("A shape rides in on the first wave: pale, hollow, wearing the sea like a shroud.")
  slow_print(EARTH + "Earth: " + RESET + "Stone drinks water, Rowan. Remember that.")
  wraith = make_enemy("Brine Wraith", 60, 7, "water")
  while True:
    if fight(player, wraith):
      break
    slow_print("You climb onto a cold stone, coughing. The wraith is still circling.")
    player["hp"] = player["max_hp"]
    wraith = make_enemy("Brine Wraith", 60, 7, "water")
  player["hp"] = player["max_hp"]

  slow_print("The wraith dissolves into foam and sinks away.")
  slow_print("Where the sea has pulled back, a stair of white stone leads down into the deep.")
  pause()

  slow_print("You descend, step by step, between walls of held-back water.")
  slow_print("At the bottom lies a circular chamber, and in its center, the Well of Ages: a wide, bone-dry shaft of pale stone.")
  slow_print("A tall figure covered with seaweed stands over it, its hands folded like a priest at an altar.")
  time.sleep(1)
  slow_print(WATER + "Water: " + RESET + "The Keeper. It guarded the Well for ten thousand years.")
  slow_print(WATER + "Water: " + RESET + "Whatever was taken from here has taken its mind as well. Be gentle with it.")
  pause()

  slow_print("You touch its hand.")
  slow_print("The keeper opens its eyes. They are two pools of black, still water.")
  while True:
    keeper = make_enemy("Drowned keeper", 95, 10, "water")
    if fight(player, keeper):
      break
    slow_print("You fall at the Keeper's foot, soaked and shaking.")
    player["hp"] = player["max_hp"]
  player["hp"] = player["max_hp"]


  time.sleep(1)
  slow_print("The Keeper's body slumps. The black water sinks out of it, and it sinks to its knees.")
  slow_print("It reaches for you. You almost step back. Then it touches your forehead, gently, once, like a blessing.")
  slow_print("Then it crumbles into the sand.")
  time.sleep(1)
  slow_print("At the bottom of the Well, a circle is burned clean into the stone, the same clean edges as the one in the volcano.")
  slow_print("Whatever did this had the same hand.")
  time.sleep(1)

  slow_print("You kneel at the lip of the Well and lower both hands into the dry stone.")
  slow_print("Cold gathers in your palms, and it is heavy, so heavy it drags your arms down.")
  slow_print(WATER + "Water: " + RESET + "You are holding it too tightly, Rowan.")
  slow_print(WATER + "Water: " + RESET + "Water doesn't break through what it meets. It flows around it. It carries it.")
  slow_print(WATER + "Water: " + RESET + "You have been carrying something for a very long time.")
  time.sleep(1)
  slow_print("'I can't,' you whisper. 'If I start, I won't stop.'")
  slow_print(WATER + "Water: " + RESET + "That is what the sea is for.")
  time.sleep(1.5)

  slow_print("You think of the night of the fire.")
  slow_print("You never got to say goodbye. Not to your mother. Not to your father. You didn't even get to see them.")
  slow_print("Nine years, and you have never once let yourself cry for them.")
  time.sleep(1)
  slow_print("Something gives in your chest.")
  slow_print("A single drop forms in the dry stone. Then a thread. Then a spring, rising and rising, until the Well is brimming with clear, bright water.")
  slow_print(WATER + "Water: " + RESET + "There. You don't have to bottle everything up.")
  pause()

  player["mastery"]["water"] += 1
  player.setdefault("sources", []).append("Well of Ages")
  slow_print(WATER + f"The Well of Ages flows. Water mastery is now {player['mastery']['water']}." + RESET)
  pause()
  slow_print(WATER + "Water: " + RESET + "Two sources are restored. Two remain.")
  slow_print(EARTH + "Earth: " + RESET + "The Root is next. Mind the ceiling. Mine is not as patient as theirs.")
  slow_print("Suddenly, a low rumble shakes the ground beneath your feet.")
  slow_print("The stone beneath the Well splits open, revealing a jagged tunnel sloping deep into the bedrock.")
  slow_print("Dust and loose gravel rain from the archway as a distant tremor echoes from below.")
  slow_print(EARTH + "Earth: " + RESET + "Move, Rowan. Before the earth decides to close the door.")
  slow_print("You steady yourself and descend into the dark caverns of The Root.")
  pause()
  return True

if __name__ == "__main__":
  test_player = {"name": "Rowan", "hp": 100, "max_hp": 100,
                "mastery": {"fire": 2, "water": 1, "earth": 1, "air": 1}}
  run([], test_player)
