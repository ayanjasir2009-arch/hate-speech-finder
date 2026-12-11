
import os
import joblib
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

MODEL_PATH = os.path.join(
    os.path.dirname(__file__),
    "model",
    "hate_speech_model.joblib"
)

model = joblib.load(MODEL_PATH)

@app.get("/")
def home():
    return render_template("index.html")


@app.post("/analyze")
def analyze():
    data = request.get_json(silent=True) or {}
    text = (data.get("text") or "").strip()

    if not text:
        return jsonify(error="Please enter a sentence."), 400

    if len(text) > 1000:
        return jsonify(error="Please keep your text under 1,000 characters."), 400

    try:
        prediction = model.predict([text])[0]

        categories = {
            0: "Hate speech",
            1: "Offensive language",
            2: "Neutral",
            "hate speech": "Hate speech",
            "offensive language": "Offensive language",
            "neither": "Neutral",
            "neutral": "Neutral"
        }

        category = categories.get(
            prediction,
            categories.get(str(prediction).lower(), str(prediction))
        )

        confidence = 0

        if hasattr(model, "predict_proba"):
            probabilities = model.predict_proba([text])[0]
            confidence = round(float(max(probabilities)) * 100)

        return jsonify(
            category=category,
            confidence=confidence,
            explanation="The machine-learning model classified the entered text.",
            suggestion="Remember to communicate respectfully and treat everyone fairly.",
            disclaimer="AI classifications can be wrong. Context and sarcasm may be difficult to interpret."
        )

    except Exception as error:
        print("Analysis error:", error)
        return jsonify(error="Something went wrong while analysing the text."), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)