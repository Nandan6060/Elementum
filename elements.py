BEATS = {"water": "fire", "fire": "air", "air": "earth", "earth": "water"}

def get_multiplier(attacker, defender):
  if defender is None:
    return 1
  if BEATS[attacker] == defender:
    return 2
  if BEATS.get(defender) == attacker:
    return 0.5
  return 1