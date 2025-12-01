from sklearn.tree import DecisionTreeClassifier

# ---------------- TRAINING DATA ----------------
# Columns: [Age, Income, Gender, Marital Status]
# Gender: Female=0, Male=1
# Income: Low=1, Medium=2, High=3
# Marital Status: Single=0, Married=1

X = [
    [18, 1, 0, 0],   # Example encoded rows (replace if needed)
    [22, 3, 0, 1],
    [19, 1, 1, 0],
    [35, 3, 0, 1],
    [45, 1, 1, 1],
    [50, 2, 0, 0],
    [29, 2, 1, 1]
]

# Target (Buys Lipstick?)
y = ["No", "No", "Yes", "Yes", "Yes", "No", "Yes"]


# ---------------- BUILD DECISION TREE ----------------
model = DecisionTreeClassifier()
model.fit(X, y)

# ---------------- TEST INPUT ----------------
# Test Data: [Age > 35, Income Medium, Gender Female, Married]
# Encoding: Age=40 (example numeric), Income=2, Gender=0, Married=1

test_input = [[40, 2, 0, 1]]

# ---------------- PREDICT ----------------
prediction = model.predict(test_input)

print("Prediction for the test customer:", prediction[0])
