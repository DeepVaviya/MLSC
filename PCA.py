import pandas as pd
from sklearn.datasets import load_wine
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

# Option A: If given a CSV file (like Iris.csv)
# df = pd.read_csv('Iris.csv')
# X = df.drop(columns=['Id', 'Species'])   # drop any ID or text/target columns

# Option B: If given a built-in sklearn dataset (like wine, iris, digits)
data = load_wine()
X = data.data

# --- STEP 2: SCALE & APPLY PCA (Always the same) ---
X_scaled = StandardScaler().fit_transform(X)

pca = PCA(n_components=2)
X_pca = pca.fit_transform(X_scaled)

# --- STEP 3: OUTPUT ---
print("Original shape:", X.shape)
print("Reduced shape:", X_pca.shape)
print("Explained Variance Ratio:", pca.explained_variance_ratio_)