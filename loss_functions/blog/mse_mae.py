import numpy as np

# Scenario A: Consistent small errors (Stable)
# Off by 10 units every day.
errors_stable = np.array([10, 10, 10, 10, 10])

# Scenario B: Mostly perfect, one disaster (Volatile)
# Perfect 4 days, off by 50 on the 5th.
errors_volatile = np.array([0, 0, 0, 0, 50])

print("--- How the Loss Functions See Risk ---")
# MAE treats them identically (Average error is 10)
print(f"MAE Stable Score:   {np.mean(np.abs(errors_stable))}") 
print(f"MAE Volatile Score: {np.mean(np.abs(errors_volatile))}")
print("-" * 20)
# MSE screams at the volatility (50^2 is huge)
print(f"MSE Stable Score:   {np.mean(errors_stable**2)}")
print(f"MSE Volatile Score: {np.mean(errors_volatile**2)}")