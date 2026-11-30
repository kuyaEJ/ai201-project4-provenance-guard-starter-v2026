# Milestone 1: In/Out Shape of Two Endpoints

**app.py::submit**
in :text/json
out: {
    "confidence": model_score, # combined_signals model and style
    "content_id": content_id,
    "creator_id": creator_id,
    "guess": score_to_label
    "label": label,
    "model_score": model_score,
    "style_score": style_score,
    "text_length": len(payload.get("text", "Couldn't get length")),
}, 200

**detector.py::model_score** 
in: text
out: float

**stylometry.py::style_signal**
in: text
out: float