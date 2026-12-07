import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score

df=pd.read_csv('Salary_Data.csv')
X=df['YearsExperience'].values.reshape(-1,1)
Y=df['Salary'].values

model=LinearRegression()
model.fit(X,Y)

print("Intercept:", model.intercept_)
print("Slope:", model.coef_[0])

prediction=model.predict([[6]])
print("Predicted Salary for 6 years experience:", prediction[0])

plt.scatter(X,Y)
plt.plot(X,model.predict(X))
plt.tight_layout()
plt.show()