import random
import matplotlib.pyplot as plt

def plot_results(iterations, switch_percentages, stay_percentages):
    """Plot the win percentages over time for both strategies."""
    plt.figure(figsize=(10, 6))
    plt.plot(iterations, switch_percentages, label='Switch Strategy', linewidth=2)
    plt.plot(iterations, stay_percentages, label='Stay Strategy', linewidth=2)
    
    plt.xlabel('Number of Games')
    plt.ylabel('Win Percentage (%)')
    plt.title('Monty Hall Problem: Win Percentages Over Time')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.show()

def main():
    n = 10000

    doors = [True, False, False]
    switch_wins = 0
    stay_wins = 0
    
    # Lists to store percentages over time
    switch_percentages = []
    stay_percentages = []
    iterations = []

    for i in range(n):
        random.shuffle(doors)

        initial_choice = random.randint(0, 2)

        host_options = [j for j in range(3) if j != initial_choice and not doors[j]]
        host_opens = random.choice(host_options)

        remaining_doors = [j for j in range(3) if j != initial_choice and j != host_opens]
        switch_choice = remaining_doors[0]

        if doors[switch_choice]:
            switch_wins += 1
        if doors[initial_choice]:
            stay_wins += 1
        
        # Calculate percentages every 100 iterations
        if (i + 1) % 100 == 0:
            total_games = i + 1
            switch_percentage = (switch_wins / total_games) * 100
            stay_percentage = (stay_wins / total_games) * 100
            
            switch_percentages.append(switch_percentage)
            stay_percentages.append(stay_percentage)
            iterations.append(total_games)

    # Plot the results
    plot_results(iterations, switch_percentages, stay_percentages)

    print(f"Final Results after {n} games:")
    print(f"Switch wins: {switch_wins} ({(switch_wins/n)*100:.2f}%)")
    print(f"Stay wins: {stay_wins} ({(stay_wins/n)*100:.2f}%)")


if __name__ == "__main__":
    main()