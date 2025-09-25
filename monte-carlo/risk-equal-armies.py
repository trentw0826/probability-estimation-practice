import random
import matplotlib.pyplot as plt
import numpy as np

def main():
    n = 100000
    initial_armies = 10
    
    outcomes = {}
    
    
    for i in range(n):
        attacker_remaining, defender_remaining = simulate_battle(initial_armies, initial_armies)
        outcome = (attacker_remaining, defender_remaining)
        outcomes[outcome] = outcomes.get(outcome, 0) + 1
        
        if (i + 1) % 10000 == 0:
            print(f"Completed {i + 1:,} simulations...")
    
    probabilities = {outcome: count / n for outcome, count in outcomes.items()}
    
    display_results_table(probabilities, initial_armies)
    
    plot_results(probabilities, initial_armies, n)


def display_results_table(probabilities, initial_armies):
    print("\n" + "="*80)
    print("BATTLE OUTCOME PROBABILITIES")
    print("="*80)
    print(f"{'Attacker Armies':<15} {'Defender Armies':<15} {'Probability':<12} {'Percentage':<10}")
    print("-" * 80)
    
    sorted_outcomes = sorted(probabilities.items(), key=lambda x: (-x[0][0], x[0][1]))
    
    attacker_total_wins = 0
    defender_total_wins = 0
    
    for (att_armies, def_armies), prob in sorted_outcomes:
        percentage = prob * 100
        print(f"{att_armies:<15} {def_armies:<15} {prob:<12.4f} {percentage:<10.2f}%")
        
        if def_armies == 0:
            attacker_total_wins += prob
        else:
            defender_total_wins += prob
    
    print("-" * 80)
    print(f"SUMMARY:")
    print(f"Attacker wins territory: {attacker_total_wins:.4f} ({attacker_total_wins*100:.2f}%)")
    print(f"Defender holds territory: {defender_total_wins:.4f} ({defender_total_wins*100:.2f}%)")
    print("="*80)


def plot_results(probabilities, initial_armies, n):
    attacker_wins = {}
    defender_wins = {}
    
    for (att_armies, def_armies), prob in probabilities.items():
        if def_armies == 0:
            attacker_wins[att_armies] = prob
        else:  # Defender won (attacker has 1 army)
            defender_wins[def_armies] = prob
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
    
    if attacker_wins:
        armies = sorted(attacker_wins.keys())
        probs = [attacker_wins[a] for a in armies]
        
        ax1.bar(armies, probs, alpha=0.7, color='red', edgecolor='black')
        ax1.set_xlabel('Attacker Armies Remaining')
        ax1.set_ylabel('Probability')
        ax1.set_title('Attacker Victories\n(Defender has 0 armies)')
        ax1.grid(True, alpha=0.3)
        ax1.set_xticks(armies)
        
        ax1.yaxis.set_major_formatter(plt.FuncFormatter(lambda y, _: f'{y:.1%}'))
    
    if defender_wins:
        armies = sorted(defender_wins.keys())
        probs = [defender_wins[d] for d in armies]
        
        ax2.bar(armies, probs, alpha=0.7, color='blue', edgecolor='black')
        ax2.set_xlabel('Defender Armies Remaining')
        ax2.set_ylabel('Probability')
        ax2.set_title('Defender Victories\n(Attacker has 1 army)')
        ax2.grid(True, alpha=0.3)
        ax2.set_xticks(armies)
        
        ax2.yaxis.set_major_formatter(plt.FuncFormatter(lambda y, _: f'{y:.1%}'))
    
    plt.suptitle(f'Risk Battle Outcomes: {initial_armies} vs {initial_armies} Armies\n({n:,} simulations)', 
                 fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.show()


def simulate_battle(attacking_army_count, defending_army_count):
    while attacking_army_count > 1 and defending_army_count > 0:
        attacking_rolls = min(3, attacking_army_count - 1)
        defending_rolls = min(2, defending_army_count)
        
        attacker_dice = get_rolls(attacking_rolls)
        defender_dice = get_rolls(defending_rolls)
        
        for att_die, def_die in zip(attacker_dice, defender_dice):
            if att_die > def_die:  # Attacker wins on strictly higher roll
                defending_army_count -= 1
            else:  # Defender wins on ties
                attacking_army_count -= 1
    
    return attacking_army_count, defending_army_count


def get_rolls(num_rolls):
    """Generate dice rolls and return them sorted in descending order."""
    return sorted([random.randint(1, 6) for _ in range(num_rolls)], reverse=True)


if __name__ == "__main__":
    main()