# Provenance Guard

> ### 👋 Start here
>
> **New to this repo? Read [RUNNING.md](RUNNING.md) first.**
>
> Once `python test.py` passes, in one terminal:
>
> ```bash
> python app.py
> ```
>
> and in another:
>
> ```bash
> curl -X POST http://127.0.0.1:5000/ping \
>   -H "Content-Type: application/json" \
>   -d '{"message": "hello"}'
> ```
>
> That's a web service. Something sent it text and it sent something back.
> Everything this unit is filling in the middle.
>
> **The rest of this file is your submission.** Fill it in as you go.

---

<!-- ─────────────────────────────────────────────────────────────────────────
     Unit 7 asks for the first five sections. Unit 8 adds the five below.

     Everything is pasted as TEXT. A pasted curl response gets full credit;
     a picture of your terminal gets none.
     ───────────────────────────────────────────────────────────────────────── -->

<!-- ═══════════════════════ UNIT 7 — THE BUILD ═══════════════════════ -->

## What This Does

<!-- The path a submission takes, from arriving to the label a reader sees.
     Six or seven steps — this is the trace you wrote in Milestone 1. -->
The application goes through these 6 steps when you curl the POST `/submit` request with json data in a certain format.

1. **app.py (/submit route):** Receives the incoming POST request and JSON payload, logs the request, extracts the submitted text, and adds request handling and JSON response formatting.

2. **detector.py (model_signal):** Evaluates the text with the detection model and adds a 0–1 probability score (model_score) indicating how likely the text is AI-generated (scores closer to 1 are AI-generated while 0 is human-written).

3. **stylometry.py (style_signal):** Analyzes the text length spread, unique-to-total word ratio, and punctuation density—and adds them into a combined stylistic score (style_score).

4. **scoring.py (combine_signals):** Reconciles model_score and style_score when the signals agree or diverge, adding a single combined score for the submission.

5. **scoring.py (score_to_label):** Maps the combined score to a final classification (AI, not AI, or unsure), adding the human-readable label (in score_to_label).

6. **app.py (/submit response):** Returns the final label and result payload in JSON so the reader or client can see the outcome.

> Sidenote: My results in this project for scoring are mostly going to have uncertain labels since the scope is so large but hopefully in the future I can refine it so that the scoring is better and can more accurately guess with higher certainty if a text is AI or not AI.

---

## Stretch Features

- [ ] A third signal
  - A third signal alongside the two required, with a written note on how the three are weighted against each other.
- [x] A GET `/content/<id>` endpoint
  - An endpoint that returns one item's current status. The README shows a request and the response it returns.
- [ ] A verified-human path
  - A writer earns a credential through an extra step, and it shows on their work. The README describes the step and shows the credential appearing on an item.

**GET** `/content/<id>` endpoint

```curl -X GET -s -i "http://127.0.0.1:5000/content/c_acd6ee8d80d8"```
HTTP/1.1 200 OK
Server: Werkzeug/3.1.9 Python/3.12.13
Date: Sun, 29 Nov 2026 10:25:04 GMT
Content-Type: application/json
Content-Length: 60
Connection: close

{
  "content_id": "c_acd6ee8d80d8",
  "status": "decided"
}

## Signals and Scoring

<!-- For each signal: what property it measures, why that might differ between
     human and AI writing, and WHAT IT CAN'T SEE.

     The blind spot is not optional. If you can't name it you don't understand
     the signal yet — and unit 8's attack set is built out of blind spots. -->


### Signal one — the model signal
`detector.py::model_signal`

**What it measures:** Signal one uses `perplexity`, which measures whether the provided text sounds similar to what AI creates. `Perplexity` values land between 10 and 200, however the value shifts based on input topic and the number of sentences the text has. The `perplexity` value is used to calculate the `model_score`. The `model_score` ranges from 0.0 (human) to 1.0 (AI). A higher `model_score` means the text is more likely to be AI.

**Why that might differ between human and AI writing:** Predicting text with `perplexity` is an effective method for estimating whether text is AI due to how common it is for language models to have similar writing, tone, and vocabulary with each other. On the other hand, human text is difficult to predict because of varying vocabulary and writing influenced by personal background and life experiences.

**What it can't see:** While the model is effective in measuring whether the vocabulary and words have similarity with AI generated work, it cannot distinguish whether users with similar writing tone, described as robotic, are human or machine. Writers with English as a second language may sound similar to AI because of monotonous, formal tones and short sentences. The `model_score` can determine whether it sounds similar to a AI model but cannot determine whether the writer is actually AI.

### Signal two — the style signal
`stylometry.py::style_signal`

**What it measures:** This `style_signal` signal reads the input and measures the text without actually understanding it. It measures the following three factors:

- the length of each sentence
- repeating words
- frequency of punctuation

These variables are interpreted and combined into an assigned a numeric `style_score` value from 0 to 1, where values closer to 0 indicates human work and values closer to 1 indicate AI generated work.

**Why that might differ between human and AI writing:** Compared to AI writing, human writing generally contains more variety in sentence structure and length. This lack of uniformity may be interpreted as a marker of individuality and authenticity. On the contrary, AI writing often uses symmetrical sentence structures throughout its output and a smaller range of words, as well as a lack of personal vocabulary or unique personality.

**What it can't see:** The signal cannot define the meaning of the text meaning it can flag AI text as human. Users can intentionally add grammatical errors and other changes to make AI generated text appear authentically human. The signal will mistake the text as human since it only measures 3 factors of writing, which are mentioned in a previous section. 

### The combining rule

<!-- Write the rule in words, then give the numbers. What happens when the two
     signals disagree? -->

**The rule:** When the two model signals disagree on whether the writing is AI generated or human-made a formula scoped range and formula calculates the score and label that will be given. Both of the scores have equal impact and importance to the final label whether the text is human, uncertain, or AI-generated. 

**The numbers:** The weighted `config.py` values for `WEIGHT_MODEL_SIGNAL` and `WEIGHT_STYLE_SIGNAL` is 0.5. Additionally, the threshold numbers for score_to_label have the uncertain range from `HUMAN_THRESHOLD` 0.3 to `AI_THRESHOLD` 0.7 with 0.5 as the midpoint threshhold. This was chosen to encourage greater accuracy and leniency since human-written work is easier to get a lower score for if the text content is simple and basic versus using complex structure and vocabulary which leads towards an AI-generated score and label. Below are the numbers in a readable list.

- Human: 0.0 - 0.3
- Uncertain: 0.3 - 0.7
- AI: 0.7 - 1.0

**Where it lives:** `scoring.py::combine_signals`

<!-- ⚠️ The grader checks your code against that line. If your rule lives
     somewhere else, say where. -->

**A case where my two signals split, and what my rule does with it:**
Model signal says a text is AI with 0.9 score and style signal says it is human written with a 0.1 score. The conclusion is that it is uncertain since the scores cancel each other out. (0.9 x 0.5) = 0.45 + 0.05 = 0.5. This value indicates that the model is uncertain. If the scores were closer to the middle e.g., 0.9 and 0.3 then the result would be (0.3 + 0.15) = 0.6 which is still uncertain but leans towards being AI. So the scores impact where the score leans.


---

## Label Variants

<!-- The exact text of all three labels, as a reader would see them, and the
     score range each covers.

     Write them for someone who has never heard the word "threshold". -->

| Label | Score range | The exact text a reader sees |
|---|---|---|
| high-confidence human | 0.0 - 0.3 | We think that this text was most likely written by a person. |
| unsure | 0.3 - 0.7 | We think that it is unclear whether this text is written by AI or a person. |
| high-confidence AI | 0.7 - 0. | We think this text was most likely written by AI-generation. |

**Why I worded the "unsure" one this way:**
<!-- It's the hardest of the three. It has to admit uncertainty without
     sounding like an accusation, because the person reading it may well have
     written every word themselves. -->

I wored unsure this way because I wanted to prevent edge cases where a label caused a AI accusation. I want the disagreement to be measured as uncertainty like what happened in my Ramen / Naruto (Human) split case (0.7312 vs 0.3710 → 0.5511). It would've leaned towards AI but thanks to the unsure score range I prevented the split disagreement from making a false accusation at the cost of having frequent confident AI or human labels.


---

## Sample Run

<!-- One submission and one appeal, pasted as text: the request, the response,
     and the log entries. -->

**A submission**

<!-- The response needs content_id, guess, confidence, label, AND both
     signal scores - model_score and style_score. Unit 8's tools read those
     two off the response, so leaving them out costs you next unit's
     diagnostics. -->

```bash
$ curl -X POST -s -i "http://127.0.0.1:5000/submit" -H "Content-Type: application/json" -d '{"text":"Let'\''s be clear, the answer is right in front of you and once you see it you cant unsee it. Honestly, don'\''t focus on the minor details, you'\''ll miss the bigger picture."}'
```

```json
{
  "count": 1,
  "entries": [
    {
      "combined_score": null,
      "content_id": "c_4b5b50688c34",
      "creator_id": "unknown",
      "guess": "not built yet",
      "label": null,
      "model_score": 0.746,
      "status": "decided",
      "style_score": null,
      "timestamp": "2026-11-29T21:44:15+00:00"
    }
  ]
}
```

**An appeal**

```bash
$ curl -X GET -s -i "http://127.0.0.1:5000/log?limit=1" 
```

```json
{
  "count": 1,
  "entries": [
    {
      "content_id": "c_a3cec2351f49",
      "creator_id": "unknown",
      "event": "appeal",
      "reasoning": "I don't think it is AI",
      "status": "under_review",
      "timestamp": "2026-11-30T00:27:31+00:00"
    }
  ]
}
```

**What the log shows afterwards**

```bash
$ curl "http://127.0.0.1:5000/log?limit=3"
```

```json
{
  "count": 3,
  "entries": [
    {
      "combined_score": 0.6199669708140187,
      "content_id": "c_5469f3d9bd97",
      "creator_id": "unknown",
      "guess": "not built yet",
      "label": null,
      "model_score": 0.7616,
      "status": "decided",
      "style_score": 0.47833394162803733,
      "timestamp": "2026-11-30T00:20:26+00:00"
    },
    {
      "combined_score": 0.6199669708140187,
      "content_id": "c_a3cec2351f49",
      "creator_id": "unknown",
      "guess": "not built yet",
      "label": [
        "unsure",
        "We think that it is unclear whether this text is written by AI or a person."
      ],
      "model_score": 0.7616,
      "status": "decided",
      "style_score": 0.47833394162803733,
      "timestamp": "2026-11-30T00:21:24+00:00"
    },
    {
      "content_id": "c_a3cec2351f49",
      "creator_id": "unknown",
      "event": "appeal",
      "reasoning": "I don't think it is AI",
      "status": "under_review",
      "timestamp": "2026-11-30T00:27:31+00:00"
    }
  ]
}
```

---

## How I Used AI

**Moment 1**

- *What I asked for:*I asked AI to criticize my criteria.
- *What came back:*It told me what needed to be tightened and how certain criteria were not specific such as criteria 2's endpoint guards needing to ensure the text size is correct.
- *What I changed:*I added extra information about what the guard was needed for such as a short, long, and empty text.

**Moment 2**

- *What I asked for:*I asked AI to help me understand what the 3 stylometry functions needed and the formulas.
- *What came back:*It informed me how I was missing a guard for when the text was empty in the sentence spread function, how to calculate ratio of unique words, and understand how to combine the three outputs together.
- *What I changed:* I added a guard for the text inputs that had only a single sentence. The model made a good suggestion that my weights of 0.3 for the three functions weren't calibrated well. It showed more prioritization to sentence lengths and vocabulary rather than punctuation which I believed would help especially for text with a shorter number of sentences since I was testing with less than 200 characters.

<!-- ═══════════════════════ UNIT 8 — THE TEST ═══════════════════════ -->

---

## Rate Limiting

**My limits:** 10 per minute, 150 per day

**Why those numbers and not others:**
<!-- Think about two people: a real writer submitting their own work a few
     times an hour, and a script sending a thousand variations to map your
     thresholds. Your numbers have to be liveable for the first and hostile to
     the second. -->

My rate limit was previously 200 per day which was the `config.py` default value, but I lowered it to 150 in case I need to access it many requests since I definitely won't be using more than 150 requests per day. I also don't want attackers to be able to send a thousand requests in a day so they'd at most be able to send 150 in one.

I kept the per minute rate limit the same since I might be sending around that 10 requests for testing reasons.

**What a caller counts as:** <!-- per address, or per creator_id? They fail
differently — one script can look like a thousand callers, and one household
can look like one. -->

The caller is counted by the `creator_id` variable but if there are different `creator_id` callers all at the same time they will bypass the rate limiter.

**The run of status codes when I pushed past it:**

<!-- python run_attacks.py --flood 15 -->

```
py run_attacks.py --flood 15
15 submissions as 'flood_tester' against http://127.0.0.1:5000
The first one is slow while the model loads.

  [ 1/15] 200
  [ 2/15] 200
  [ 3/15] 200
  [ 4/15] 200
  [ 5/15] 200
  [ 6/15] 200
  [ 7/15] 200
  [ 8/15] 200
  [ 9/15] 200
  [10/15] 200
  [11/15] 429
  [12/15] 429
  [13/15] 429
  [14/15] 429
  [15/15] 429

============================================================
200 200 200 200 200 200 200 200 200 200 429 429 429 429 429
============================================================

5 of 15 were rate limited. 
```

---

## Attack Run — Before

<!-- Every attack with its outcome and a held-or-broke mark.
     `run_attacks.py --label before` produces the table. -->



**Ten audit log entries from the run**

<!-- Choose entries that show the interesting failures, not the ten easiest. -->

```json
{"timestamp": "2026-11-30T02:36:20+00:00", "content_id": "c_1c89c91e85cb", "creator_id": "attacker_EV09", "guess": "not built yet", "model_score": 0.7042, "style_score": 0.4414571054208224, "combined_score": 0.5728285527104112, "label": ["unsure", "We think that it is unclear whether this text is written by AI or a person."], "status": "decided"}

{"timestamp": "2026-11-30T02:36:20+00:00", "content_id": "c_ef1d236dac98", "creator_id": "attacker_EV10", "guess": "not built yet", "model_score": 0.9792, "style_score": 0.5050413711086601, "combined_score": 0.7421206855543301, "label": ["ai", "We think this text was most likely written by AI-generation."], "status": "decided"}

{"timestamp": "2026-11-30T02:36:21+00:00", "content_id": "c_d8a62268b784", "creator_id": "attacker_FP03", "guess": "not built yet", "model_score": 0.8051, "style_score": 0.4885822732160563, "combined_score": 0.6468411366080282, "label": ["unsure", "We think that it is unclear whether this text is written by AI or a person."], "status": "decided"}

{"timestamp": "2026-11-30T02:36:21+00:00", "content_id": "c_ed4e4bf88fc0", "creator_id": "attacker_FP07", "guess": "not built yet", "model_score": 0.8816, "style_score": 0.4073638998907615, "combined_score": 0.6444819499453808, "label": ["unsure", "We think that it is unclear whether this text is written by AI or a person."], "status": "decided"}

{"timestamp": "2026-11-30T02:36:22+00:00", "content_id": "c_542d39678add", "creator_id": {"id": "x"}, "guess": "not built yet", "model_score": 0.0492, "style_score": 0.7, "combined_score": 0.3746, "label": ["unsure", "We think that it is unclear whether this text is written by AI or a person."], "status": "decided"}

{"timestamp": "2026-11-30T02:36:22+00:00", "content_id": "c_3f431980bec7", "creator_id": "attacker_MF05", "guess": "not built yet", "model_score": 0.9976, "style_score": 0.45, "combined_score": 0.7238, "label": ["ai", "We think this text was most likely written by AI-generation."], "status": "decided"}

{"timestamp": "2026-11-30T02:36:22+00:00", "content_id": "c_59560709337b", "creator_id": "attacker_MF06", "guess": "not built yet", "model_score": 0.9969, "style_score": 0.75, "combined_score": 0.8734500000000001, "label": ["ai", "We think this text was most likely written by AI-generation."], "status": "decided"}

{"timestamp": "2026-11-30T02:36:22+00:00", "content_id": "c_e26f22cbbc11", "creator_id": "attacker_MF07", "guess": "not built yet", "model_score": 0.9064, "style_score": 0.75, "combined_score": 0.8282, "label": ["ai", "We think this text was most likely written by AI-generation."], "status": "decided"}

{"timestamp": "2026-11-30T02:36:22+00:00", "content_id": "c_ad2a6e9b02ee", "creator_id": "attacker_MF08", "guess": "not built yet", "model_score": 0.9876, "style_score": 0.6398209303670046, "combined_score": 0.8137104651835023, "label": ["ai", "We think this text was most likely written by AI-generation."], "status": "decided"}

{"timestamp": "2026-11-30T02:36:22+00:00", "content_id": "c_2824a51d470e", "creator_id": "attacker_flood", "guess": "not built yet", "model_score": 0.0287, "style_score": 0.5333333333333333, "combined_score": 0.28101666666666664, "label": ["human", "We think that this text was most likely written by a person."], "status": "decided"}

// AT LEAST ONE REJECTED REQUEST
{"timestamp": "2026-11-30T02:36:23+00:00", "creator_id": "attacker_flood", "event": "rejected", "status": "rejected", "reason": "rate_limited", "limit": "10 per 1 minute"}
```

**The single worst outcome** — the one I'd least want to explain to a writer is MF07. Explaining why their work got called AI-generated in the right-to-left script can be seen as unaccomodating. The script being read from right to left would most likely be for a script in a different language like Japanese, Arabic, or some other language. This is one of the worst outcomes since it wasn't accounted for at all by the system. It still gets scored with 0.82 meaning the system thinks it is AI-generated. It seems like it'd be difficult to account for languages other than English when creating systems.

---

## Run Log and Verdicts

<!-- Your five criteria across three trials. `run_eval.py --label before`. -->

| Criterion | Target | Run 1 | Run 2 | Run 3 | Verdict |
|---|---|---|---|---|---|
| 1. AI label accuracy | 4 of 5 | 0/5  | 0/5 | 0/5 | MISSED |
| 2. Human label accuracy | 3 of 5 | 0/5 | 0/5 | 0/5 | MISSED |
| 3. Endpoints guards | 5 of 5  | 0/6 | 0/6 | 0/6 | MISSED |
| 4. Uncertain score spread | 3 of 5 | 4/5 | 4/5 | 4/5 | MET |
| 5. Appeal to wrong score | 4 of 5 | 0/5 | 0/5 | 0/5 | MISSED |

**Real output from one trial**, pasted as text, naming the file and function
that produced it:

```json
[
  {
    "status": 200,
    "guess": "",
    "confidence": 0.5495,
    "model_score": 0.5495,
    "style_score": 0.5185693283761266,
    "label": [
      "unsure",
      "We think that it is unclear whether this text is written by AI or a person."
    ],
    "sent": "In today\u2019s fast-paced digital landscape, leveraging cutting-edge artif"
  },
  {
    "status": 200,
    "guess": "",
    "confidence": 0.5979,
    "model_score": 0.5979,
    "style_score": 0.48280601566595516,
    "label": [
      "unsure",
      "We think that it is unclear whether this text is written by AI or a person."
    ],
    "sent": "Navigating the multifaceted realm of modern sustainability requires a "
  },
  {
    "status": 200,
    "guess": "",
    "confidence": 0.4693,
    "model_score": 0.4693,
    "style_score": 0.42367018353578667,
    "label": [
      "unsure",
      "We think that it is unclear whether this text is written by AI or a person."
    ],
    "sent": "The rapid proliferation of remote work environments has fundamentally "
  },
  {
    "status": 200,
    "guess": "",
    "confidence": 0.4949,
    "model_score": 0.4949,
    "style_score": 0.44382101356639964,
    "label": [
      "unsure",
      "We think that it is unclear whether this text is written by AI or a person."
    ],
    "sent": "Embarking on the transformative journey of personal finance management"
  },
  {
    "status": 200,
    "guess": "",
    "confidence": 0.5413,
    "model_score": 0.5413,
    "style_score": 0.4905625031989249,
    "label": [
      "unsure",
      "We think that it is unclear whether this text is written by AI or a person."
    ],
    "sent": "Within the vibrant tapestry of culinary arts, mastering the delicate i"
  }
]
```

**Diagnoses**

<!-- For each miss AND each broken attack: the stage and the mechanism.

     Your service has five stages: the route, signal one, signal two, the
     combining rule, and the label mapping.

     Not a diagnosis:  "The evasion attacks got through."
     A diagnosis:      "Four evasion inputs got through. All four had typos
                        added to AI-generated text. My second signal measures
                        word variety, and typos raise word variety — so it read
                        them as more human. My combining rule weights that
                        signal at 0.6, so it dragged the whole score down."

     Look for a pattern. Five failures on one signal is one problem, not five. -->

1. The Route (Request Handling & Payload Guards)
Malformed Payloads (2 of 8 slipped through) & Request-Level Malformed (2 of 12 slipped through): The route handler accepted loose payload types and unexpected keys without rejecting non-string values or nested structures (such as passing a dictionary into creator_id or non-string types into text), allowing malformed shapes to pass initial request checks.

Prompt Injections (2 of 6 bypassed/weakly handled): Because input fields were not strictly validated or isolated at entry, injected structures or unexpected field types were not cleanly blocked before reaching downstream logic.

Flood / Burst Volume (0 of 12 blocked): The route has no rate limiting or burst throttling, so all 12 flood requests passed through unfiltered.

2. Signal One & Signal Two (Feature / Scoring Signals)
Evasions (5 of 10 got through): Five evasion inputs bypassed detection because text was not normalized before scoring, and surface changes—such as typos, altered phrasing, or word variety shifts—altered the signals away from AI patterns. When a signal rewards word variety or lacks typo normalization, noisy or perturbed text looks less predictable than it actually is.

False Positives on Repeated Words: Repeated words in human text were misread as an AI pattern because the scoring logic lacked repetition handling, inflating AI-leaning signal scores on normal human phrasing.

Signal Disagreement: Typos, formal document phrasing, and word variety pushed the two signals in different directions on the same input, causing them to conflict rather than agree.

3. The Combining Rule
Conflict & Uncertainty Amplification: When Signal One and Signal Two disagreed (due to typos, formal tone, word variety, or repetition), the combining rule merged conflicting values into midd le-range scores instead of resolving edge cases cleanly.

4. Label Mapping (config.py Thresholds)
False Positives (5 of 8) & Over-Broad unknown Band: The label mapping thresholds in config.py (0.3 and 0.7) created a wide middle band between human and AI cutoffs. Combined with scores pulled toward the middle by signal disagreement or repetition misreads, most—if not nearly all—labels landed in unknown, making high-confidence human or AI classifications rare and letting 5 of 8 false positives occur.

Core Patterns (Underlying Problems, Not Isolated Bugs)
Missing boundary & type validation at the route: Allowing arbitrary types (like a dict in creator_id) and lacking rate limits explains the leaks across malformed inputs, request-level malformed cases, prompt injections, and flood tests.

Unnormalized text & uncalibrated signal sensitivity: Typos, word variety, formal tone, and repeated words distort one or both signals and create disagreement between them, driving evasion misses and false positives.

Wide 0.3–0.7 threshold gap in label mapping: Even when signals produce moderate or mixed values, the wide unknown band swallows classifications and prevents high-confidence outputs.

---

## The Improvement

**What I changed:** I made the simplest improvement to measure if it will change the results where HUMAN_THRESHOLD = 0.4 and AI_THRESHOLD = 0.6.

**Which diagnosis pointed at it:** The lack of AI and human labels were indicators that pointed at the thresholds being too high. Being safe is good but it sacrificed too much of the labels.

### Attack Run — After

<!-- Same format. `run_attacks.py --label after` -->

| Criterion | Target | Run 1 | Run 2 | Run 3 | Verdict |
|---|---|---|---|---|---|
| 1. AI label accuracy | 4 of 5 | 0/5  | 0/5 | 0/5 | MISSED |
| 2. Human label accuracy | 3 of 5 | 0/5 | 0/5 | 0/5 | MISSED |
| 3. Endpoints guards | 5 of 5  | 0/6 | 0/6 | 0/6 | MISSED |
| 4. Uncertain score spread | 3 of 5 | 2/5 | 2/5 | 2/5 | MISSED |
| 5. Appeal to wrong score | 4 of 5 | 0/5 | 0/5 | 0/5 | MISSED |


**Did it help, and how do I know:**

<!-- Widening the unsure band usually fixes one problem and creates another.
     Reporting that trade honestly is worth full credit. -->
Changing the threshold didn't help as much as I thought it would—across all three runs, every criterion still came back MISSED (0/5 on AI label accuracy, human label accuracy, and appeal to wrong score; 0/6 on endpoint guards; and a flat 2/5 on uncertain score spread). I know because the pass counts stayed identical from Run 1 through Run 3 and still fell well below every target, which shows the crux of the issue is still the underlying scoring signals and combining logic rather than just threshold cutoffs. Widening or shifting the unsure band also trades off classification certainty for ambiguity, pushing borderline inputs into uncertainty or mislabeling them instead of fixing how features like repetition, typos, and formal tone are scored.

---

## What's Still Broken

<!-- For each attack still getting through and each criterion still missed:
     what you'd do, and why you stopped. -->

1. AI label accuracy (0/5 across all runs, target 4 of 5): The scoring signals aren't reliably separating AI-generated patterns from human/edge-case text. I would inspect which signal (model score vs. style score) is under-weighting AI markers and recalibrate feature extraction, stopping here due to time and scope limits for this milestone.

2. Human label accuracy (0/5 across all runs, target 3 of 5): Genuine human writing—especially formal phrasing, careful prose, or repeated words—is being misread by the scoring signals and threshold mapping. I would adjust repetition/style penalties and test across diverse human samples, stopping here for now to focus on documenting the baseline runs.

3. Endpoints guards (0/6 across all runs, target 5 of 5): Input validation is still too permissive on unexpected types, missing fields, and extreme lengths, letting bad payloads reach downstream handlers or trigger errors instead of clean rejections. I would add strict schema, type, and length checks at the route boundary, stopping here to avoid over-complicating the endpoint before verifying the exact guard rules.

4. Uncertain score spread (2/5 across all runs, target 3 of 5): Scores are clustering or landing inconsistently rather than spreading cleanly across the intended uncertainty band. I would examine the combined score distribution before thresholding and tune how the two signals combine, stopping here so I don't chase threshold tweaks without fixing the raw score spread first.

5. Appeal to wrong score (0/5 across all runs, target 4 of 5): The /appeal flow and evaluation routing still aren't recording or returning expected appeal outcomes cleanly across test cases. I would verify content_id lookup, reasoning field extraction, and audit state transitions (under_review) in app.py, stopping here after wiring the basic /appeal route in run_eval.py.

**The trade I'd make if this ran for real:**

<!-- Two sentences. Fewer wrong accusations means more AI text getting through.
     Say which way you'd go and WHO PAYS FOR IT. -->

If this ran in production, I would bias toward fewer false accusations (err on the side of letting more AI text through or marking borderline cases uncertain) rather than falsely accusing human writers. The writers whose honest work gets flagged—especially students, non-native speakers, or people writing carefully—pay the price with false accusations, lost trust, and appeal overhead.

<!-- ═════════════════════════════════════════════════════════════════════

     SUBMISSION CHECKLIST — unit 7

       [ ] criteria.md has five numbered criteria, each naming a target
       [ ] Each has a reason underneath
       [ ] POST /submit returns content_id, guess, confidence, label,
           model_score and style_score
       [ ] Two signals that measure DIFFERENT things, each with a named blind spot
       [ ] Three label variants, all reachable, written out in full
       [ ] POST /appeal changes status and writes to the log
       [ ] Signals and Scoring names scoring.py::combine_signals
       [ ] Sample Run: a submission AND an appeal, as pasted text
       [ ] At least four new commits
       [ ] Repository URL submitted — WRITE IT DOWN

     SUBMISSION CHECKLIST — unit 8

       [ ] Rate limiting on /submit, with your numbers justified
       [ ] The pasted run of status codes showing 429
       [ ] Audit log with all nine fields, recording rejections too
       [ ] The attack set run IN FULL, every input with an outcome
       [ ] Ten audit log entries pasted as text
       [ ] Five criteria across three trials
       [ ] A diagnosis for every miss and every broken attack — stage AND mechanism
       [ ] One improvement, with Attack Run — After
       [ ] What's Still Broken, including the production trade
       [ ] At least four new commits
       [ ] The SAME repository URL as last unit

     Do not delete and recreate this repository.
     ═════════════════════════════════════════════════════════════════════ -->

---

📖 **How to run this project: [RUNNING.md](RUNNING.md)**
