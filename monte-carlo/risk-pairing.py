import random

def main():
    print("(attacking rolls, defending rolls) => (attacker win %, defender win %)")
    n = 100000

    max_attacking_rolls = 3
    max_defending_rolls = 2

    for attacking_rolls in range(1, max_attacking_rolls + 1):
        for defending_rolls in range(1, max_defending_rolls + 1):
            attacker_wins = 0
            defender_wins = 0

            for _ in range(n):
                attacker = get_rolls(attacking_rolls)
                defender = get_rolls(defending_rolls)

                for a, d in zip(attacker, defender):
                    if a > d:   # Attacker only wins on a strictly higher roll
                        attacker_wins += 1
                    else:
                        defender_wins += 1

            total_battles = attacker_wins + defender_wins
            print(f"{(attacking_rolls, defending_rolls)} => ({attacker_wins/total_battles:.3f}%, {defender_wins/total_battles:.3f}%)")

def get_rolls(num_rolls):
    return sorted([random.randint(1, 6) for _ in range(num_rolls)], reverse=True)

if __name__ == "__main__":
    main()