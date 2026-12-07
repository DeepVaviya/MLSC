import pandas as pd
from sklearn.datasets import load_wine
from sklearn.preprocessing import StandardScaler
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis

# Option A: Built-in sklearn dataset
wine = load_wine()
X = wine.data
y = wine.target

# Option B: CSV file
# df = pd.read_csv('Iris.csv')
# X = df.drop(columns=['Id', 'Species'])
# y = df['Species']

# --- STEP 2: EVERYTHING BELOW THIS STAYS THE SAME ---
scaled_X = StandardScaler().fit_transform(X)

lda = LinearDiscriminantAnalysis(n_components=2)
X_lda = lda.fit_transform(scaled_X, y)

print("Original shape:", X.shape)
print("Reduced shape:", X_lda.shape)
print("Explained Variance Ratio:", lda.explained_variance_ratio_)