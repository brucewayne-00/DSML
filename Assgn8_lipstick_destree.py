from sklearn.tree import DecisionTreeClassifier

# ---------------- TRAINING DATA ----------------
# Format: [Age, Income, Gender, Marital Status]
# Gender: Female=0, Male=1
# Income: Low=1, Medium=2, High=3
# Marital Status: Single=0, Married=1

X = [
    [18, 1, 0, 0],
    [22, 3, 0, 1],
    [19, 1, 1, 0],
    [35, 3, 0, 1],
    [45, 1, 1, 1],
    [50, 2, 0, 0],
    [29, 2, 1, 1]
]

# Target values: whether customer bought lipstick
y = ["No", "No", "Yes", "Yes", "Yes", "No", "Yes"]

# ---------------- BUILD DECISION TREE ----------------
model = DecisionTreeClassifier()
model.fit(X, y)

# ---------------- TEST DATA ----------------
# Test case: Age = 21-35 -> use a mid value (example: 25)
# Income = Low -> 1
# Gender = Male -> 1
# Married -> 1

test_data = [[25, 1, 1, 1]]

# ---------------- PREDICT ----------------
prediction = model.predict(test_data)

print("Prediction for test customer:", prediction[0])
