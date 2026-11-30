# Milestone 1: False Positive Traceback
```
"Let's be clear, the answer is right in front of you and once you see it you cant unsee it. Honestly, don't focus on the minor details, you'll miss the bigger picture."
```

Trace the false positive. A real writer submits real work and your system calls it AI. Follow that person through your service. What score did they get? What did the label say to them? What can they do about it?

This is the scenario that decides your thresholds. Everything in Milestone 4 comes back to it.

---
curl -X POST -s -i "http://127.0.0.1:5000/submit" -H "Content-Type: application/json" -d '{"text":"Let'\''s be clear, the answer is right in front of you and once you see it you cant unsee it. Honestly, don'\''t focus on the minor details, you'\''ll miss the bigger picture."}'        
HTTP/1.1 200 OK
Server: Werkzeug/3.1.9 Python/3.12.13
Date: Sun, 29 Nov 2026 16:48:40 GMT
Content-Type: application/json
Content-Length: 194
Connection: close

{
  "confidence": 0.746,
  "content_id": "hardcoded",
  "creator_id": "unknown",
  "guess": "",
  "label": "not built yet",
  "model_score": 0.746,
  "style_score": null,
  "text_length": 166
}

--- 
## Results:

False positive with 0.746 confidence of AI even though it is written by a human. The punctuation and the exaggerated sentence starters or feelings cause the model to think it is AI because of the tone it has. No label since it is not currently implemented. 



# Milestone 3: Getting endpoint with one signal
AI: The coastal fog rolled in quietly just before dusk, softening the sharp edges of the pier and muting the distant hum of traffic. Along the boardwalk, a handful of runners kept a steady pace while streetlamps flickered to life one by one. Inside the corner bakery, warm trays of sourdough and cardamom buns cooled on wire racks, filling the small room with a sharp, comforting aroma that made anyone passing by slow down.
Human: It's difficult to choose what to eat today. I usually eat rice but one of my favorite foods is ramen noodles. Its really tasty and part of why I like it is because of a show I watched when I was little called Naruto.
In between: "Let's be clear, the answer is right in front of you and once you see it you cant unsee it. Honestly, don't focus on the minor details, you'll miss the bigger picture."


# 3 Tests Detector/Model_signal

## AI
py detector.py "The coastal fog rolled in quietly just before dusk, softening the sharp edges of the pier and muting the distant hum of traffic. Along the boardwalk, a handful of runners kept a steady pace while streetlamps flickered to life one by one. Inside the corner bakery, warm trays of sourdough and cardamom buns cooled on wire racks, filling the small room with a sharp, comforting aroma that made anyone passing by slow down."
Loading gpt2 (first run downloads ~550 MB)…
`loss_type=None` was set in the config but it is unrecognized. Using the default loss: `ForCausalLMLoss`.
perplexity     44.4
model_signal   0.5050   (higher = more likely AI)

## In between
py detector.py "Let's be clear, the answer is right in front of you and once you see it you cant unsee it. Honestly, don't focus on the minor details, you'll miss the bigger picture."

Loading gpt2 (first run downloads ~550 MB)…
`loss_type=None` was set in the config but it is unrecognized. Using the default loss: `ForCausalLMLoss`.
perplexity     22.9
model_signal   0.7460   (higher = more likely AI)

## Human
py detector.py "It's difficult to choose what to eat today. I usually eat rice but one of my favorite foods is ramen noodles. Its really tasty and part of why I like it is because of a show I watched when I was little called Naruto."
Loading gpt2 (first run downloads ~550 MB)…
`loss_type=None` was set in the config but it is unrecognized. Using the default loss: `ForCausalLMLoss`.
perplexity     24.1
model_signal   0.7312   (higher = more likely AI)





# 3 Tests Stylometer/style_signal


## AI

py stylometry.py "The coastal fog rolled in quietly just before dusk, softening the sharp edges of the pier and muting the distant hum of traffic. Along the boardwalk, a handful of runners kept a steady pace while streetlamps flickered to life one by one. Inside the corner bakery, warm trays of sourdough and cardamom buns cooled on wire racks, filling the small room with a sharp, comforting aroma that made anyone passing by slow down."
3 sentences, 73 words

sentence_length_spread   0.2747344922479539
type_token_ratio         0.7945205479452054
punctuation_density      0.3287671232876712
style_signal             0.4702050949267769   (higher = more likely AI)

All zeros? These are stubs — Milestone 4 is where you build them.

## In between
py stylometry.py "Let's be clear, the answer is right in front of you and once you see it you cant unsee it. Honestly, don't focus on the minor details, you'll miss the bigger picture."

2 sentences, 32 words

sentence_length_spread   0.128564869306645
type_token_ratio         0.84375
punctuation_density      0.75
style_signal             0.6265208088120098   (higher = more likely AI)

All zeros? These are stubs — Milestone 4 is where you build them.

## Human

py stylometry.py "It's difficult to choose what to eat today. I usually eat rice but one of my favorite foods is ramen noodles. Its really tasty and part of why I like it is because of a show I watched when I was little called Naruto."
3 sentences, 44 words

sentence_length_spread   0.448232912079251
type_token_ratio         0.8181818181818182
punctuation_density      0.2727272727272727
style_signal             0.3710224622916098   (higher = more likely AI)

All zeros? These are stubs — Milestone 4 is where you build them.


## Results on test pieces, where they agree, disagree, and where they split.
1. `Coastal Fog` is **AI**. Model signal says 0.5050 (Borderline AI) while style signal said 0.4702 (Borderline Human). The gap is 0.0348 and they're in a soft agreement since the hover around the midpoint
2. `Let's be clear` is **in-between AI and human.** Model signal says 0.7460 (Strong AI) while style_signal says 0.6265 (Moderate AI). The gap is 0.1195 and they're in agreement that it is AI-leaning, though model is 0.12 higher.
3. `Ramen/Naruto`  is Human. Model signal says 0.7312 (Strong AI) while style signal says 0.3710 (Human). The gap is 0.3602 which is a hard split (direct contradiction).

**Where they agree:** Both signals consistently score **model_signal higher than style_signal** across all three samples, and both decisively flag the "In-between" piece as AI (0.75 and 0.63). On the AI piece, their scores are virtually tied (0.51 vs 0.47), placing both right on the decision boundary.

**Where they disagree:** On the Human piece, the signals diverge by 0.36 points and land on opposite sides of the 0.50 threshold.


## The Split Case Your Combining Rule Must Handle

**The Case: Test Piece #3 (Human — Ramen / Naruto)**
**Input:** "It's difficult to choose what to eat today. I usually eat rice but one of my favorite foods is ramen noodles. Its really tasty and part of why I like it is because of a show I watched when I was little called Naruto."
**Scores:** model_signal = 0.7312 vs. style_signal = 0.3710

**Why it splits:**
  -Why model_signal gets fooled: The vocabulary is simple, conversational, and uses predictable everyday phrasing ("difficult to choose", "favorite foods", "when I was little"). Because GPT-2 assigns high probability to common, straightforward next-word predictions, perplexity drops to 24.1 and triggers a false-positive AI score.
	-Why style_signal catches it: The sentence lengths vary naturally (sentence_length_spread = 0.448—the highest of all three tests), and punctuation density is low (0.273), keeping the style score firmly in human territory.

What this means for your combining rule: A simple 50/50 average ((0.7312 + 0.3710) / 2 = 0.5511) would still misclassify this human text as AI. Your combining rule either needs to weight style_signal more heavily when perplexity is low on short/casual text, or use a tie-breaker/veto rule when sentence_length_spread indicates high human burstiness.




# 4 Tests

**Clearly AI:** In today'\''s fast-paced digital landscape, one thing is clear: AI-driven innovation isn'\''t just an option—it'\''s a necessity! Let'\''s dive into the tapestry of scalable, holistic growth.
**Lightly AI:** I forgot to charge my phone before leaving the house this morning. Now I'\''m borrowing a charger from a coworker, hoping it gets me to five percent before lunch.
**Clearly Human:** I'\''m tired. I tried to do work but I don'\''t know. It feels like I shouldn'\''t. I tried to look for a place to work but I just couldn'\''t find anywhere that would hire me.
**Formal Human:** The encouragement and support I'\''ve recieved drives me forward. The thought that one day I might be able to repay them motivates me to increase my effort.


**Clearly AI**
curl -X POST -s -i "http://127.0.0.1:5000/submit" -H "Content-Type: application/json" -d '{"text":"In today'\''s fast-paced digital landscape, one thing is clear: AI-driven innovation isn'\''t just an option—it'\''s a necessity! Let'\''s dive into the tapestry of scalable, holistic growth."}'
HTTP/1.1 200 OK
Server: Werkzeug/3.1.9 Python/3.12.13
Date: Sun, 29 Nov 2026 23:48:47 GMT
Content-Type: application/json
Content-Length: 216
Connection: close

{
  "confidence": 0.7616,
  "content_id": "c_f26d2e92119b",
  "creator_id": "unknown",
  "guess": "",
  "label": "not built yet",
  "model_score": 0.7616,
  "style_score": 0.47833394162803733,
  "text_length": 179
}

**Lightly AI**
curl -X POST -s -i "http://127.0.0.1:5000/submit" -H "Content-Type: application/json" -d '{"text":"I forgot to charge my phone before leaving the house this morning. Now I'\''m borrowing a charger from a coworker, hoping it gets me to five percent before lunch."}'
HTTP/1.1 200 OK
Server: Werkzeug/3.1.9 Python/3.12.13
Date: Sun, 29 Nov 2026 23:49:28 GMT
Content-Type: application/json
Content-Length: 214
Connection: close

{
  "confidence": 0.6253,
  "content_id": "c_0304698e42d1",
  "creator_id": "unknown",
  "guess": "",
  "label": "not built yet",
  "model_score": 0.6253,
  "style_score": 0.479759349255087,
  "text_length": 159
}

**Clearly Human**
curl -X POST -s -i "http://127.0.0.1:5000/submit" -H "Content-Type: application/json" -d '{"text":"I'\''m tired. I tried to do work but I don'\''t know. It feels like I shouldn'\''t. I tried to look for a place to work but I just couldn'\''t find anywhere that would hire me."}'
HTTP/1.1 200 OK
Server: Werkzeug/3.1.9 Python/3.12.13
Date: Sun, 29 Nov 2026 23:50:35 GMT
Content-Type: application/json
Content-Length: 214
Connection: close

{
  "confidence": 0.863,
  "content_id": "c_7d2d309dd944",
  "creator_id": "unknown",
  "guess": "",
  "label": "not built yet",
  "model_score": 0.863,
  "style_score": 0.31600256317669373,
  "text_length": 164
}

**Formal Human:**
curl -X POST -s -i "http://127.0.0.1:5000/submit" -H "Content-Type: application/json" -d '{"text":"The encouragement and support I'\''ve recieved drives me forward. The thought that one day I might be able to repay them motivates me to increase my effort."}'
HTTP/1.1 200 OK
Server: Werkzeug/3.1.9 Python/3.12.13
Date: Sun, 29 Nov 2026 23:51:20 GMT
Content-Type: application/json
Content-Length: 215
Connection: close

{
  "confidence": 0.7273,
  "content_id": "c_abbe0a7eff4b",
  "creator_id": "unknown",
  "guess": "",
  "label": "not built yet",
  "model_score": 0.7273,
  "style_score": 0.4494358055752127,
  "text_length:  153,
}

