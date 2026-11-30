Milestone 1: 7 steps
1. app.py (/submit route): Receives the incoming POST request and JSON payload, logs the request, extracts the submitted text, and adds request handling and JSON response formatting.

2. detector.py (model_signal): Evaluates the text with the detection model and adds a 0–1 probability score (model_score) indicating how likely the text is AI-generated (scores closer to 1 are AI-generated while 0 is human-written).

3. stylometry.py (style_signal): Analyzes the text length spread, unique-to-total word ratio, and punctuation density—and adds them into a combined stylistic score (style_score).

4. scoring.py (combine_signals): Reconciles model_score and style_score when the signals agree or diverge, adding a single combined score for the submission.

5. scoring.py (score_to_label): Maps the combined score to a final classification (AI, not AI, or unsure), adding the human-readable label (in score_to_label).

6. app.py (/submit response): Returns the final label and result payload in JSON so the reader or client can see the outcome.