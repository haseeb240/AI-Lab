
import os
import joblib
import pandas as pd

from flask import Flask, render_template, request

app = Flask(__name__)

# Load trained model
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(BASE_DIR, "model", "model.joblib")

saved_data = joblib.load(model_path)

model = saved_data["model"]
accuracy = saved_data["accuracy"] * 100


@app.route("/", methods=["GET", "POST"])
def home():
    prediction = None
    error = None

    if request.method == "POST":
        try:
            sweetness = float(request.form["sweetness"])
            sourness = float(request.form["sourness"])
            weight = float(request.form["weight_g"])

            if not 0 <= sweetness <= 10:
                raise ValueError("Sweetness must be between 0 and 10.")

            if not 0 <= sourness <= 10:
                raise ValueError("Sourness must be between 0 and 10.")

            if not 50 <= weight <= 300:
                raise ValueError("Weight must be between 50 and 300 grams.")

            data = pd.DataFrame(
                [[sweetness, sourness, weight]],
                columns=["sweetness", "sourness", "weight_g"]
            )

            prediction = model.predict(data)[0]

        except ValueError as e:
            error = str(e)

        except Exception as e:
            error = f"Prediction error: {e}"

    return render_template(
        "index.html",
        prediction=prediction,
        accuracy=round(accuracy, 2),
        error=error
    )


if __name__ == "__main__":
    app.run(debug=True)
