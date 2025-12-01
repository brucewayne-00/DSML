from sklearn.tree import DecisionTreeClassifier

# ---- TRAINING DATA ----
# (Age, Income, Gender, MaritalStatus)
X = [
    [21, 1, 0, 0],   # Example dummy values
    [25, 2, 0, 1],
    [19, 1, 1, 0],
    [35, 3, 0, 1],
    [45, 1, 1, 1],
    [50, 2, 0, 0],
    [29, 3, 1, 1]
]

# Target: Buy lipstick or not
y = ["No", "No", "Yes", "Yes", "Yes", "No", "Yes"]

# ---- TRAIN MODEL ----
model = DecisionTreeClassifier()
model.fit(X, y)

# ---- TEST INPUT ----
# Test data: [Age < 21, Income = Low, Gender = Female, Marital Status = Married]
# Encoding:
# Age < 21 → 18 (example numeric)
# Income Low → 1
# Gender Female → 0
# Married → 1
test_data = [[18, 1, 0, 1]]

# ---- PREDICT ----
prediction = model.predict(test_data)

print("Prediction for test data:", prediction[0])
