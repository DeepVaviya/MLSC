import pandas as pd

# --- STEP 1: DEFINE FUZZY RULES (CHANGE THRESHOLDS & LABELS FOR YOUR QUESTION) ---
def fuzzy_controller(val):
    if val <= 15:
        return "Low"        # For Q2: val < 10 -> "Low Quality"
    elif val <= 30:
        return "Medium"     # For Q2: val < 12 -> "Medium Quality"
    else:
        return "High"       # For Q2: else -> "High Quality"

# --- STEP 2: RUN CONTROLLER (USE ONLY ONE OPTION) ---

# Option A: Single user input (Q1 - Temperature & Fan Speed)
temp = int(input("Enter Temperature (0-40): "))
print("Temperature =", temp, "C")
print("Fan Speed =", fuzzy_controller(temp))

# Option B: CSV dataset column (Q2 - Wine Quality)
# df = pd.read_csv("winequality-red.csv")
# df["Predicted Quality"] = df["alcohol"].apply(fuzzy_controller)
# print(df[["alcohol", "Predicted Quality"]].head(10))