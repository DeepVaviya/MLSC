import numpy as np
import pandas as pd
from minisom import MiniSom
from sklearn.datasets import load_iris

# --- STEP 1: LOAD DATA (USE ONLY ONE OPTION) ---

# Option A: Direct data given in exam
data = np.array([
    [150, 45],
    [160, 50],
    [170, 65],
    [180, 75],
    [190, 90]
])

# Option B: Built-in dataset or CSV file
# data = load_iris().data
# data = pd.read_csv('Iris.csv').drop(columns=['Id', 'Species']).values

# --- STEP 2: EVERYTHING BELOW THIS STAYS THE SAME ---
data = data / data.max(axis=0)

# Use (2, 2) and 100 for small direct data; use (5, 5) and 500 for full datasets
som = MiniSom(2, 2, data.shape[1])
som.random_weights_init(data)
som.train(data, 100)

print("Winning Neurons:")
for sample in data:
    print(sample, "->", som.winner(sample))