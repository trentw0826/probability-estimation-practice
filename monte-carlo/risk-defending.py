import random
import matplotlib.pyplot as plt

def main():
    n = 10000

    min_attacking_army = 2
    max_attacking_army = 20

    defender_army = 5

    attacking_army_sizes = []
    win_probabilities = []

    for attacking_army in range(min_attacking_army, max_attacking_army + 1):
        attacker_wins = 0

        for _ in range(n):
            if simulate_conflict(attacking_army, defender_army):
                attacker_wins += 1
        
        win_probability = attacker_wins / n
        attacking_army_sizes.append(attacking_army)
        win_probabilities.append(win_probability)
        
        print(f"Attacking army size: {attacking_army}, Win probability: {win_probability:.3f}")
    
    # Plot the results
    plot_win_probabilities(attacking_army_sizes, win_probabilities, defender_army, n, min_attacking_army, max_attacking_army)


def plot_win_probabilities(attacking_army_sizes, win_probabilities, defender_army, n, min_attacking_army, max_attacking_army):
    """Plot the win probabilities with threshold lines at 50% and 80%."""
    plt.figure(figsize=(10, 6))
    plt.plot(attacking_army_sizes, win_probabilities, 'b-o', linewidth=2, markersize=6)
    
    # Add threshold lines
    plt.axhline(y=0.5, color='orange', linestyle='--', linewidth=2, alpha=0.7, label='50% threshold')
    plt.axhline(y=0.8, color='red', linestyle='--', linewidth=2, alpha=0.7, label='80% threshold')
    
    plt.xlabel('attacking-army-size')
    plt.ylabel('attacking-win-probability')
    plt.title(f'Risk Battle Simulation: Attacker Win Probability vs Army Size\n(Defender has {defender_army} armies, {n} simulations per point)')
    plt.grid(True, alpha=0.3)
    plt.xlim(min_attacking_army - 0.5, max_attacking_army + 0.5)
    plt.ylim(0, 1)
    
    # Add some formatting
    plt.xticks(range(min_attacking_army, max_attacking_army + 1))
    plt.gca().yaxis.set_major_formatter(plt.FuncFormatter(lambda y, _: f'{y:.1%}'))
    
    # Add legend for threshold lines
    plt.legend()
    
    plt.tight_layout()
    plt.show()


def simulate_conflict(attacking_army_count, defending_army_count):
    while attacking_army_count > 1 and defending_army_count > 0:
        attacking_rolls = min(3, attacking_army_count - 1)
        defending_rolls = min(2, defending_army_count)

        attacker = get_rolls(attacking_rolls)
        defender = get_rolls(defending_rolls)

        for a, d in zip(attacker, defender):
            if a > d:   # Attacker only wins on a strictly higher roll
                defending_army_count -= 1
            else:
                attacking_army_count -= 1

    return attacking_army_count > 1


def get_rolls(num_rolls):
    return sorted([random.randint(1, 6) for _ in range(num_rolls)], reverse=True)

    
if __name__ == "__main__":
    main()