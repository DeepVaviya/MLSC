# --- STEP 1: WRITE DERIVATIVES & INITIAL VALUE FROM GIVEN EQUATION ---
def first_derivative(x):
    return 2 * x + 4

def second_derivative(x):
    return 2

x = 7
iterations = 9

# --- STEP 2: EVERYTHING BELOW THIS STAYS THE SAME ---
print("Iterations\tx")
for i in range(iterations):
    print(i + 1, "\t\t", round(x, 4))
    x = x - first_derivative(x) / second_derivative(x)