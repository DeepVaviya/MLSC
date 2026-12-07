import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
import matplotlib.pyplot as plt

df = pd.read_csv("gender_submission.csv")

X = df['PassengerId'].values.reshape(-1, 1)
Y = df['Survived' ]. values

model = LogisticRegression()
model.fit(X, Y)

test_ids=[[893], [1306]]
predictions= model.predict(test_ids)
print("Predictions for [893, 1306] =", predictions)

probability = model.predict_proba(test_ids)
print("Probability array:\n", probability)

X_line = np.linspace(X.min(), X.max()).reshape(-1, 1)
Y_prob = model.predict_proba(X_line)[:, 1]

plt.scatter(X, Y)
plt.plot(X_line, Y_prob)

plt.tight_layout()
plt.show()