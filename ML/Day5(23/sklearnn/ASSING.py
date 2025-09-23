# Marriage Prediction with Plotting
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# -----------------------------
# 1. Dummy dataset
# -----------------------------
data = {
    "Age": [22, 25, 28, 32, 35, 40, 23, 30, 27, 45],
    "Income": [15, 25, 30, 40, 60, 70, 18, 55, 35, 80],
    "EducationYears": [12, 14, 16, 16, 18, 18, 12, 17, 15, 20],
    "JobStability": [1, 2, 3, 5, 7, 10, 1, 8, 4, 12],
    "Married": [0, 0, 1, 1, 1, 1, 0, 1, 1, 1]
}

df = pd.DataFrame(data)

# -----------------------------
# 2. Features and Target
# -----------------------------
X = df[["Age", "Income", "EducationYears", "JobStability"]]
y = df["Married"]

# -----------------------------
# 3. Train/Test Split
# -----------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

# -----------------------------
# 4. Train Model
# -----------------------------
model = LogisticRegression()
model.fit(X_train, y_train)

# -----------------------------
# 5. Predictions
# -----------------------------
y_pred = model.predict(X_test)
y_prob = model.predict_proba(X_test)[:, 1]  # probability of being married

print("Predictions:", y_pred)
print("Actual:", y_test.values)
print("Accuracy:", accuracy_score(y_test, y_pred))

# -----------------------------
# 6. Plot Actual vs Predicted
# -----------------------------
plt.figure(figsize=(8, 5))
plt.scatter(range(len(y_test)), y_test, color="blue", label="Actual (0=No, 1=Yes)")
plt.scatter(range(len(y_pred)), y_pred, color="red", marker="x", label="Predicted")
plt.title("Actual vs Predicted Marriage Status")
plt.xlabel("Test Sample Index")
plt.ylabel("Marriage Status")
plt.legend()
plt.grid(True)
plt.show()

# -----------------------------
# 7. Predict a new male & plot probability
# -----------------------------
new_data = [[29, 35, 15, 3]]
prediction = model.predict(new_data)
prob = model.predict_proba(new_data)[0]

print("Marriage Prediction:", "Married" if prediction[0] == 1 else "Not Married")
print("Probabilities [Not Married, Married]:", prob)

# Bar plot for probability
plt.figure(figsize=(6, 4))
plt.bar(["Not Married", "Married"], prob, color=["orange", "green"])
plt.title("Marriage Probability for New Male (Age=29, Income=35k, Edu=15, Job=3yrs)")
plt.ylabel("Probability")
plt.ylim(0, 1)
plt.show()
