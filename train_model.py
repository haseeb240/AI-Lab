import os
import joblib
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, f1_score

# Load and inspect the public Iris dataset
iris = load_iris(as_frame=True)
X, y = iris.data, iris.target

print("Dataset shape:", X.shape)
print("\nMissing values:\n", X.isnull().sum())
print("\nClass counts:\n", y.value_counts().sort_index())

# 60% train, 20% validation, 20% test; preserve class proportions
X_train, X_temp, y_train, y_temp = train_test_split(
    X, y, test_size=0.40, random_state=42, stratify=y
)
X_val, X_test, y_val, y_test = train_test_split(
    X_temp, y_temp, test_size=0.50, random_state=42, stratify=y_temp
)

models = {
    "Decision Tree": DecisionTreeClassifier(max_depth=4, random_state=42),
    "KNN": make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=5))
}

results = {}
print("\nVALIDATION COMPARISON")
for name, estimator in models.items():
    estimator.fit(X_train, y_train)
    pred = estimator.predict(X_val)
    acc = accuracy_score(y_val, pred)
    macro_f1 = f1_score(y_val, pred, average="macro")
    results[name] = macro_f1
    print(f"{name}: accuracy={acc:.4f}, macro_f1={macro_f1:.4f}")

best_name = max(results, key=results.get)
best_model = models[best_name]

# Evaluate the chosen model once on the reserved test set
test_pred = best_model.predict(X_test)
test_accuracy = accuracy_score(y_test, test_pred)
test_macro_f1 = f1_score(y_test, test_pred, average="macro")

print(f"\nSelected model: {best_name}")
print(f"Held-out test accuracy: {test_accuracy:.4f}")
print(f"Held-out test macro F1: {test_macro_f1:.4f}")

os.makedirs("model", exist_ok=True)
joblib.dump({
    "model": best_model,
    "model_name": best_name,
    "features": list(X.columns),
    "target_names": list(iris.target_names),
    "test_accuracy": test_accuracy,
    "test_macro_f1": test_macro_f1,
}, "model/model.joblib")

print("\nSaved model/model.joblib")
