import random
# import matplotlib.pyplot as plt

def main():
    simulation_counts = [100, 1000, 10000, 100000, 1000000]
    results = []

    for n in simulation_counts:
        total_payout = 0
        max_payout = 0
        for _ in range(n):
            payout = get_payout()
            total_payout += payout
            max_payout = max(max_payout, payout)
        average_payout = total_payout / n
        results.append(average_payout)
        
        if len(results) > 1:
            change = average_payout - results[-2]
            print(f"Average payout for {n} simulations: {average_payout}, Max payout: {max_payout}, Change: {change:.2f}")
        else:
            print(f"Average payout for {n} simulations: {average_payout}, Max payout: {max_payout}")

def get_payout():
    k = 1
    while random.randint(0, 1) == 0:
        k += 1
    return 2 ** k

if __name__ == "__main__":
    main()