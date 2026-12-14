
# Part 1: Train and evaluate Fruit Classification Model

import os
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, confusion_matrix

# Fictional fruit dataset
df = pd.DataFrame({
    "sweetness": [
        2, 3, 3, 4, 4, 5, 3, 4,
        6, 7, 7, 8, 8, 9, 6, 7,
        5, 6, 7, 8, 8, 9, 7, 6
    ],

    "sourness": [
        9, 8, 7, 8, 7, 6, 9, 6,
        3, 2, 3, 2, 1, 1, 4, 3,
        4, 3, 2, 3, 2, 1, 4, 2
    ],

    "weight_g": [
        85, 90, 100, 110, 95, 105, 115, 120,
        140, 150, 155, 160, 170, 180, 135, 145,
        170, 190, 200, 210, 220, 230, 195, 185
    ],

    "fruit": ["Lemon"] * 8 + ["Orange"] * 8 + ["Apple"] * 8
})

# Select input features and target
X = df[["sweetness", "sourness", "weight_g"]]
y = df["fruit"]

# Split dataset into training and testing
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42,
    stratify=y
)

print("Training:", X_train.shape)
print("Testing:", X_test.shape)

# Train Decision Tree Classifier
model = DecisionTreeClassifier(
    max_depth=3,
    random_state=42
)

model.fit(X_train, y_train)

# Predict test data
y_pred = model.predict(X_test)

# Calculate accuracy
accuracy = accuracy_score(y_test, y_pred)

print(f"Test Accuracy: {accuracy * 100:.2f}%")

# Display confusion matrix
cm = confusion_matrix(
    y_test,
    y_pred,
    labels=["Apple", "Lemon", "Orange"]
)

print("\nConfusion Matrix:")
print(cm)

# Create model folder
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
model_dir = os.path.join(BASE_DIR, "model")
os.makedirs(model_dir, exist_ok=True)

# Save model and accuracy together
joblib.dump(
    {
        "model": model,
        "accuracy": accuracy
    },
    os.path.join(model_dir, "model.joblib")
)

print("\nModel saved successfully!")
print("Saved as model/model.joblib")
