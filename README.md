# VIBE — AI-Powered Music Recommendation Chatbot

VIBE is a student prototype that classifies the mood expressed in a user's text and recommends tracks from a small music catalogue.

## Run on macOS / PyCharm

1. Open this folder in PyCharm.
2. Open the PyCharm Terminal.
3. Create and activate a virtual environment (optional if PyCharm already created one):
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Train the text classifier and print its evaluation:
   ```bash
   python -m src.train_model
   ```
6. Launch the chatbot:
   ```bash
   streamlit run app.py
   ```

The first training run creates `models/mood_classifier.joblib`. The app can also trigger training automatically if the model file is missing.

## Project design

- **Mood classifier:** TF-IDF text features + Logistic Regression, trained on `data/mood_training_data.csv`.
- **Recommendation engine:** a transparent weighted ranking algorithm using mood, genre, artist and energy preferences. This is not a second trained model.
- **Interface:** Streamlit chatbot-style interface.
- **Testing:** `pytest`.

## Important research and evaluation limitations

The included labelled dataset is a small, manually curated prototype dataset created to make the project runnable. It is not a representative sample of real users, and its test accuracy should not be presented as proof of real-world emotional understanding. Expand and document the dataset, compare model settings, inspect the confusion matrix, and test varied user-written examples. Mood labels describe the emotion expressed in text, not a user's true internal state.

The catalogue is a small demonstration set. Track links open search results; VIBE does not host or stream copyrighted music. Check song metadata and links before final submission.

## Suggested next development steps

1. Add more independently labelled examples and document how labels were assigned.
2. Compare at least two model configurations and record accuracy, precision, recall and F1.
3. Test ambiguous, mixed and very short messages.
4. Ask a small group of testers to rate recommendation relevance, with consent and without collecting sensitive personal data.
5. Reflect on dataset bias, mood-label simplification, privacy, copyright and the limitations of emotion inference.

## Suggested GitHub description

A Python chatbot prototype using a supervised text classifier to estimate expressed mood and a content-based ranking algorithm to recommend music.
