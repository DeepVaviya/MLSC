import random
import pandas as pd

# --- STEP 1: SET RANGE & FITNESS FUNCTION (USE ONLY ONE OPTION) ---

# Option A: Math equation optimization (Program 1: maximize x^2 from 0 to 31)
max_val = 31
def fitness(x):
    return x ** 2

# Option B: CSV dataset optimization (Program 2: highest FinalGrade row)
# df = pd.read_csv("student_performance.csv")
# max_val = len(df) - 1
# def fitness(x):
#     return df.loc[x, "FinalGrade"]

# --- STEP 2: EVERYTHING BELOW THIS STAYS THE SAME ---
population = [random.randint(0, max_val) for _ in range(6)]
print("Initial Population:", population)

for generation in range(5):
    print("\nGeneration:", generation + 1)
    for x in population:
        print(x, "Fitness:", fitness(x))

    parents = sorted(population, key=fitness, reverse=True)[:2]
    print("Selected Parents:", parents)

    child1 = (parents[0] + parents[1]) // 2
    child2 = parents[0]

    if random.random() < 0.3:
        child1 = random.randint(0, max_val)
    if random.random() < 0.3:
        child2 = random.randint(0, max_val)

    population = parents + [child1, child2]
    while len(population) < 6:
        population.append(random.randint(0, max_val))

best = max(population, key=fitness)

# --- STEP 3: PRINT BEST SOLUTION (MATCH YOUR CHOSEN OPTION) ---
print("\nBest Solution:", best)
print("Maximum Fitness:", fitness(best))

# For Option B (uncomment if using CSV):
# print("\nBest Student:\n", df.loc[best])