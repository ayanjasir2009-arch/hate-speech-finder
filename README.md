# SpeakSafe — Hate Speech Detection Project

A responsive school-project website inspired by the structure of the sample Hate Speech Finder site. It includes project information and an AI-powered text analyser using Google's Gemini API.

## What's included
- Home/intro section, mission, process explanation and interactive analyser
- Three labels: Hate speech, Offensive language, Neutral
- Short explanation, constructive suggestion and estimated confidence
- Responsive layout for phones, tablets and computers
- Gemini API key stays on the server (never put it in HTML or JavaScript)

## Run it on your computer

1. Install Python 3.10 or newer.
2. Open a terminal in this folder.
3. Create and activate a virtual environment (optional but recommended):
   - Windows: `py -m venv .venv` then `.venv\\Scripts\\activate`
   - macOS/Linux: `python3 -m venv .venv` then `source .venv/bin/activate`
4. Install packages: `pip install -r requirements.txt`
5. Make a copy of `.env.example` named `.env`, then set your `GEMINI_API_KEY`.
6. Set the environment variable before starting the app:
   - Windows PowerShell: `$env:GEMINI_API_KEY="YOUR_KEY"`
   - macOS/Linux: `export GEMINI_API_KEY="YOUR_KEY"`
7. Start the site: `python app.py`
8. Open `http://127.0.0.1:5000` in your browser.

The `.env` file is not loaded automatically by Flask. For local development, set the environment variable in your terminal as shown above. Do not share your API key or upload it to GitHub.

## Publish it online

This is a Flask app, so it needs a Python web host (Google Sites alone cannot run the backend). A hosting provider such as Render can run the included `Procfile`.

General deployment checklist:
1. Put this folder in a private or school-approved Git repository.
2. Create a new web service on your chosen Python host and connect the repository.
3. Use `pip install -r requirements.txt` as the build command if the host asks for one.
4. Use `gunicorn app:app` as the start command if the host asks for one.
5. Add `GEMINI_API_KEY` as a secret/environment variable in the host dashboard. Optionally add `GEMINI_MODEL`.
6. Deploy and test the public address.

Ask your teacher before publishing a school project publicly or using a personal API account. Check the provider's current age, billing, and usage requirements with a parent/guardian or teacher.

## Important notes for the project report
- The model's confidence is an AI-generated estimate, not a calibrated statistical probability.
- This starter uses a general-purpose Gemini model with an instruction prompt; it is not a separately trained hate-speech classifier and does not use a labelled training dataset.
- AI can misread context, satire, quotation, reclaimed language, or local expressions. Results should not be treated as proof that a person is hateful.
- Avoid entering personal information or private conversations. The app does not save submitted text in its own database, but text is sent to the configured AI provider for analysis. Review the provider's current privacy terms before using it.
- For a genuine dataset-trained classifier, a labelled dataset, data cleaning, train/test split, evaluation metrics and model training would be a separate next stage.
