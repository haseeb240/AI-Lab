from flask import Flask, render_template, request
import joblib
import numpy as np

app = Flask(__name__)

# Load the saved estimator and metadata once when the app starts
artifact = joblib.load("model/model.joblib")
model = artifact["model"]
model_name = artifact["model_name"]
features = artifact["features"]
target_names = artifact["target_names"]
test_accuracy = artifact["test_accuracy"]

# Plausible input bounds based on the observed Iris dataset ranges,
# rounded slightly for convenient visitor input.
RANGES = {
    "sepal length (cm)": (4.0, 8.0),
    "sepal width (cm)": (2.0, 4.5),
    "petal length (cm)": (1.0, 7.0),
    "petal width (cm)": (0.1, 2.5),
}

@app.route("/", methods=["GET", "POST"])
def home():
    prediction = None
    error = None
    submitted = {}
    result = None

    if request.method == "POST":
        values = []
        for feature in features:
            raw = request.form.get(feature, "").strip()
            submitted[feature] = raw

            if not raw:
                error = f"{feature} is required."
                break
            try:
                value = float(raw)
            except ValueError:
                error = f"{feature} must be a numeric value."
                break

            low, high = RANGES[feature]
            if not low <= value <= high:
                error = f"{feature} must be between {low} and {high} cm."
                break
            values.append(value)

        if error is None:
            row = np.array(values, dtype=float).reshape(1, -1)
            predicted_code = int(model.predict(row)[0])
            prediction = target_names[predicted_code]
            result = {
                "measurements": submitted.copy(),
                "model_name": model_name,
                "accuracy": test_accuracy * 100,
            }

    return render_template(
        "index.html",
        prediction=prediction,
        error=error,
        submitted=submitted,
        result=result,
        features=features,
        ranges=RANGES,
    )

if __name__ == "__main__":
    app.run(debug=True)
