"""Download the research dataset, train a simple text classifier, and save it."""
import io
import urllib.request
from pathlib import Path

import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline

DATA_URL = (
    "https://raw.githubusercontent.com/"
    "t-davidson/hate-speech-and-offensive-language/master/data/labeled_data.csv"
)
MODEL_DIR = Path("model")
MODEL_DIR.mkdir(exist_ok=True)

print("Downloading the labelled research dataset...")
print("Note: the original dataset contains offensive examples. You do not need to open or read the raw file.")
with urllib.request.urlopen(DATA_URL, timeout=60) as response:
    csv_bytes = response.read()

df = pd.read_csv(io.BytesIO(csv_bytes))
if not {"tweet", "class"}.issubset(df.columns):
    raise ValueError("The downloaded dataset did not have the expected columns.")

df = df[["tweet", "class"]].dropna()
df["tweet"] = df["tweet"].astype(str).str.strip()
df = df[df["tweet"] != ""]
df["class"] = df["class"].astype(int)

# Original dataset labels: 0 = hate speech, 1 = offensive language, 2 = neither.
label_names = {0: "Hate speech", 1: "Offensive language", 2: "Neutral"}
df = df[df["class"].isin(label_names)]

X_train, X_test, y_train, y_test = train_test_split(
    df["tweet"], df["class"], test_size=0.20, random_state=42, stratify=df["class"]
)

model = Pipeline([
    ("tfidf", TfidfVectorizer(
        lowercase=True, strip_accents="unicode",
        ngram_range=(1, 2), max_features=50000,
        min_df=2, sublinear_tf=True
    )),
    ("classifier", LogisticRegression(
        max_iter=1000, class_weight="balanced", random_state=42
    ))
])

print("Training the model. This may take a minute...")
model.fit(X_train, y_train)
predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)
report = classification_report(
    y_test, predictions,
    labels=[0, 1, 2],
    target_names=[label_names[i] for i in [0, 1, 2]],
    zero_division=0
)

joblib.dump(model, MODEL_DIR / "hate_speech_model.joblib")
(MODEL_DIR / "training_results.txt").write_text(
    f"Dataset rows used: {len(df)}\n"
    f"Training rows: {len(X_train)}\n"
    f"Testing rows: {len(X_test)}\n"
    f"Test accuracy: {accuracy:.3f} ({accuracy * 100:.1f}%)\n\n"
    f"Classification report:\n{report}\n",
    encoding="utf-8"
)

print("\nTraining complete!")
print(f"Test accuracy: {accuracy * 100:.1f}%")
print("Detailed results saved to model/training_results.txt")
print("Trained model saved to model/hate_speech_model.joblib")
