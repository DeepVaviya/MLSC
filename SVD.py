import numpy as np                                      
from sklearn.datasets import load_wine                  
from sklearn.preprocessing import StandardScaler        

# --- DATA LOADING ---
wine = load_wine()                                    
X = wine.data                                         

A = StandardScaler().fit_transform(X)                    # [CHANGES] Use this for full scaled dataset
# A = X[:5, :5]                                          # [CHANGES] OR use this if asked for a small slice (e.g., 5x5)

# --- CORE SVD (NEVER CHANGES) ---
U, S, VT = np.linalg.svd(A, full_matrices=False)         

print("Shape of U:", U.shape)                          
print("Singular Values (S):", S)                       
print("Shape of VT:", VT.shape)                         

# --- RECONSTRUCTION (ONLY IF ASKED IN QUESTION) ---
Sigma = np.diag(S)                                     
A_reconstructed = U @ Sigma @ VT                       

print("\nOriginal:\n", np.round(A, 2))                   
print("\nReconstructed:\n", np.round(A_reconstructed, 2))