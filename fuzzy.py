# --- STEP 1: DEFINE ELEMENTS & FUZZY SETS (ONLY THIS CHANGES) ---
x = ['A', 'B', 'C', 'D', 'E']
A = {'A': 0.2, 'B': 0.5, 'C': 0.8, 'D': 1.0, 'E': 0.6}
B = {'A': 0.7, 'B': 0.4, 'C': 0.5, 'D': 0.3, 'E': 0.9}

# --- STEP 2: EVERYTHING BELOW THIS STAYS THE SAME ---
union = {}
intersection = {}
complement_A = {}

for i in x:
    union[i] = max(A[i], B[i])
    intersection[i] = min(A[i], B[i])
    complement_A[i] = round(1 - A[i], 2)

print("Union:", union)
print("Intersection:", intersection)
print("Complement of A:", complement_A)