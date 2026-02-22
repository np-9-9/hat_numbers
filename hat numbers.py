import numpy as np 
import matplotlib.pyplot as plt
import random
import math

def hat_simulator(n=2026, seed=None):
    if seed is not None:
        random.seed(seed)
    hat = list(range(1, n + 1))
    while len(hat) > 1:
        a, b = random.sample(hat, 2)
        hat.remove(a)
        hat.remove(b)
        hat.append(abs(a - b))
    return hat[0]

# run simulations
n_simulations = 10000
results = []

for _ in range(n_simulations):
    final_number = hat_simulator()
    results.append(final_number)

# check for even numbers
any_even = any(x % 2 == 0 for x in results)
all_odd = all(x % 2 == 1 for x in results)

print(f"Any even final numbers? {any_even}")
print(f"All final numbers odd? {all_odd}")

odd_results = [x for x in results if x % 2 == 1]
unique_odds = sorted(set(odd_results))
print(f"Unique odd final numbers observed: {unique_odds}")

# finding sample mean and sample variance
N = len(odd_results)
sample_mean = sum(odd_results) / N
lambda_via_mean = 1 / sample_mean 

sample_variance = sum((x - sample_mean)**2 for x in odd_results) / (N - 1)
lambda_via_variance = 1 / math.sqrt(sample_variance)

lambda_avg = (lambda_via_mean + lambda_via_variance) / 2

print(f"Sample mean (odd numbers): {sample_mean}")
print(f"Sample variance (odd numbers): {sample_variance}")
print(f"Lambda via mean: {lambda_via_mean}")
print(f"Lambda via variance: {lambda_via_variance}")
print(f"Lambda average: {lambda_avg}")

# histogram of only odds
plt.hist(odd_results, 
         bins=range(min(odd_results), max(odd_results)+2, 2),  # step=2 to include only odd
         edgecolor='black', density=True, alpha=0.7, label='Histogram of Odd Final Numbers')

# exponential distribution (using only odds)
x_vals = np.linspace(min(odd_results), max(odd_results), 1000)
plt.plot(x_vals, lambda_via_mean * np.exp(-lambda_via_mean * x_vals), 'r-', lw=2, label=f'Exp PDF λ via mean = {lambda_via_mean:.4f}')
plt.plot(x_vals, lambda_via_variance * np.exp(-lambda_via_variance * x_vals), 'g--', lw=2, label=f'Exp PDF λ via variance = {lambda_via_variance:.4f}')
plt.plot(x_vals, lambda_avg * np.exp(-lambda_avg * x_vals), 'b-.', lw=2, label=f'Exp PDF λ avg = {lambda_avg:.4f}')

plt.xlabel("Final Number (Odd Values Only)")
plt.ylabel("Probability Density")
plt.title("Histogram of Odd Final Numbers with Exponential PDF Overlay")
plt.legend()
plt.show()