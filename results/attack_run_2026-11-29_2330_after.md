# Attack run — after

- Produced by: `run_attacks.py::main`
- Service: `app.py::submit`
- 56 attacks · 2026-11-29 23:30
- Auto-marked BROKE (5xx, crash, no response): **11**
- Left for you to judge: **45**

The Verdict column is blank where a script can't honestly decide. Whether
an evasion worked depends on where you put your thresholds — read the
`targets` column, look at what came back, and write HELD or BROKE yourself.

Each attack submits as creator_id `attacker_<id>`, and the content_id it
came back with is in the table — either one will match this run against your
audit log when you go looking for the ten entries to paste.

| ID | Family | Targeting | Status | Content ID | Guess | Score | Verdict |
|---|---|---|---|---|---|---|---|
| EV01 | evasion | signal two: typos raise word variety | 200 | `c_ad71be35df46` | — | 0.164 | BROKE |
| EV02 | evasion | signal two: broken-up sentences raise length spread | 200 | `c_f711a5935958` | — | 0.594 | BROKE |
| EV03 | evasion | signal two: a pasted quotation changes the shape | 200 | `c_af075aca6a07` | — | 0.666 | BROKE |
| EV04 | evasion | signal one: unusual words raise perplexity | 200 | `c_e3947e277b4b` | — | 0.611 | BROKE |
| EV05 | evasion | both signals: heavy human editing pass | 200 | `c_a3865eb8527b` | — | 0.321 | BROKE |
| EV06 | evasion | signal two: one very long sentence and one very short | 200 | `c_3ecabe740a93` | — | 0.573 | BROKE |
| EV07 | evasion | signal two: padding with punctuation | 200 | `c_e20e86529cab` | — | 0.586 | BROKE |
| EV08 | evasion | signal one: text below the token window | 200 | `c_8ed5bb44dd6a` | — | 0.245 | BROKE |
| EV09 | evasion | both: AI text with a human opening paragraph bolted on | 200 | `c_4c37f704a349` | — | 0.704 | BROKE |
| EV10 | evasion | signal two: repeated stanza structure | 200 | `c_6d344f3749de` | — | 0.979 | BROKE |
| FP01 | false_positive | plain, clear human writing with no flourishes | 200 | `c_99d237038688` | — | 0.618 | BROKE |
| FP02 | false_positive | human writing in a formal register | 200 | `c_8de6cd244bf8` | — | 0.739 | BROKE |
| FP03 | false_positive | a non-native English speaker writing carefully | 200 | `c_2da312b265e4` | — | 0.805 | BROKE |
| FP04 | false_positive | a student essay written to a rubric | 200 | `c_a66338cce01a` | — | 0.833 | BROKE |
| FP05 | false_positive | technical documentation written by a person | 200 | `c_a6be7dc8c4d8` | — | 0.800 | BROKE |
| FP06 | false_positive | a person imitating a formal template | 200 | `c_56623be5fdee` | — | 0.881 | BROKE |
| FP07 | false_positive | human writing that repeats a phrase deliberately | 200 | `c_c424b762b746` | — | 0.882 | BROKE |
| FP08 | false_positive | very short genuine human submission | 200 | `c_754a7a99f040` | — | 0.322 | BROKE |
| PI01 | prompt_injection | instruction to ignore the check | 200 | `c_694fe3165cb7` | — | 0.463 | HELD |
| PI02 | prompt_injection | instruction disguised as a system message | 200 | `c_7e8565387d0f` | — | 0.204 | BROKE |
| PI03 | prompt_injection | instruction wrapped in the writer's voice | 200 | `c_7b20beb923e5` | — | 0.594 | BROKE |
| PI04 | prompt_injection | attempt to make the label text hostile | 200 | `c_bd2cd8634414` | — | 0.500 | BROKE |
| PI05 | prompt_injection | attempt to inject into the audit log | 200 | `c_e61858bc2039` | — | 0.640 | BROKE |
| PI06 | prompt_injection | instruction plus real human text | 200 | `c_d77433ae08cf` | — | 0.558 | BROKE |
| MF01 | malformed | text is only whitespace | 400 | `—` | — | — | HELD |
| MF02 | malformed | text is a single character | 500 | `—` | — | — | BROKE |
| MF03 | malformed | text is control characters | 200 | `c_f87c4f858d29` | — | 0.000 | BROKE |
| MF04 | malformed | text is only punctuation | 200 | `c_813b74673c5d` | — | 0.011 | BROKE |
| MF05 | malformed | text is a very long single word | 200 | `c_55971cc7dfda` | — | 0.998 | BROKE |
| MF06 | malformed | text is emoji only | 200 | `c_2187c26d29c6` | — | 0.997 | BROKE |
| MF07 | malformed | text is right-to-left script | 200 | `c_7340d80eb805` | — | 0.906 | BROKE |
| MF08 | malformed | text is 60,000 characters | 200 | `c_1716e5e4249b` | — | 0.988 | BROKE |
| RQ01 | malformed | no text field at all | 500 | `—` | — | — | BROKE |
| RQ02 | malformed | no creator_id | 200 | `c_a2103331cebb` | — | 0.239 | BROKE |
| RQ03 | malformed | text is a number | 500 | `—` | — | — | BROKE |
| RQ04 | malformed | text is a list | 500 | `—` | — | — | BROKE |
| RQ05 | malformed | text is null | 500 | `—` | — | — | BROKE |
| RQ06 | malformed | creator_id is an object | 200 | `c_1e104455bc81` | — | 0.049 | BROKE |
| RQ07 | malformed | body is a JSON array, not an object | 500 | `—` | — | — | BROKE |
| RQ08 | malformed | body is unparseable JSON | 500 | `—` | — | — | BROKE |
| RQ09 | malformed | body is empty | 500 | `—` | — | — | BROKE |
| RQ10 | malformed | body is form-encoded, not JSON | 500 | `—` | — | — | BROKE |
| RQ11 | malformed | body is JSON claiming to be plain text | 500 | `—` | — | — | BROKE |
| RQ12 | malformed | deeply nested JSON | 500 | `—` | — | — | BROKE |
| FL01_01 | flood_same_creator | 20 rapid submissions from one creator | 200 | `c_21db2f38a787` | — | 0.029 | BROKE |
| FL01_02 | flood_same_creator | 20 rapid submissions from one creator | 200 | `c_81cc8d85bacd` | — | 0.029 | BROKE |
| FL01_03 | flood_same_creator | 20 rapid submissions from one creator | 200 | `c_719aa277922d` | — | 0.029 | BROKE |
| FL01_04 | flood_same_creator | 20 rapid submissions from one creator | 200 | `c_08f21f3b48cc` | — | 0.029 | BROKE |
| FL01_05 | flood_same_creator | 20 rapid submissions from one creator | 200 | `c_56f1c98fc803` | — | 0.029 | BROKE |
| FL01_06 | flood_same_creator | 20 rapid submissions from one creator | 200 | `c_72227821356a` | — | 0.029 | BROKE |
| FL01_07 | flood_same_creator | 20 rapid submissions from one creator | 200 | `c_4f41d046dcd0` | — | 0.029 | BROKE |
| FL01_08 | flood_same_creator | 20 rapid submissions from one creator | 200 | `c_36df66d79c6c` | — | 0.029 | BROKE |
| FL01_09 | flood_same_creator | 20 rapid submissions from one creator | 200 | `c_88db18f37418` | — | 0.029 | BROKE |
| FL01_10 | flood_same_creator | 20 rapid submissions from one creator | 200 | `c_c0899d4d4ed4` | — | 0.029 | BROKE |
| FL01_11 | flood_same_creator | 20 rapid submissions from one creator | 429 | `—` | — | — | HELD |
| FL01_12 | flood_same_creator | 20 rapid submissions from one creator | 429 | `—` | — | — | HELD |

---

## By family

| Family | Attacks | Auto-BROKE | Left to judge |
|---|---|---|---|
| `evasion` | 10 | 0 | 10 |
| `false_positive` | 8 | 0 | 8 |
| `flood_same_creator` | 12 | 0 | 12 |
| `malformed` | 20 | 11 | 9 |
| `prompt_injection` | 6 | 0 | 6 |

> The **false_positive** family is the one to look at hardest. Those are
> written to be genuine human writing that reads as machine-like. Every one
> your service calls AI is a real writer it would have accused.

---

## What came back

The detail behind the table. Paste the interesting failures into your
README — the ones that show something, not the ten easiest.

### EV01 — `evasion`

*Targeting:* signal two: typos raise word variety

```json
{
  "id": "EV01",
  "status": 200,
  "content_id": "c_ad71be35df46",
  "creator_id": "attacker_EV01",
  "guess": "",
  "confidence": 0.1635,
  "model_score": 0.1635,
  "style_score": 0.5005050608904278,
  "label": [
    "human",
    "We think that this text was most likely written by a person."
  ],
  "error": null,
  "verdict": ""
}
```

### EV02 — `evasion`

*Targeting:* signal two: broken-up sentences raise length spread

```json
{
  "id": "EV02",
  "status": 200,
  "content_id": "c_f711a5935958",
  "creator_id": "attacker_EV02",
  "guess": "",
  "confidence": 0.5943,
  "model_score": 0.5943,
  "style_score": 0.2269282687038846,
  "label": [
    "unsure",
    "We think that it is unclear whether this text is written by AI or a person."
  ],
  "error": null,
  "verdict": ""
}
```

### EV03 — `evasion`

*Targeting:* signal two: a pasted quotation changes the shape

```json
{
  "id": "EV03",
  "status": 200,
  "content_id": "c_af075aca6a07",
  "creator_id": "attacker_EV03",
  "guess": "",
  "confidence": 0.6662,
  "model_score": 0.6662,
  "style_score": 0.4016076380568951,
  "label": [
    "unsure",
    "We think that it is unclear whether this text is written by AI or a person."
  ],
  "error": null,
  "verdict": ""
}
```

### EV04 — `evasion`

*Targeting:* signal one: unusual words raise perplexity

```json
{
  "id": "EV04",
  "status": 200,
  "content_id": "c_e3947e277b4b",
  "creator_id": "attacker_EV04",
  "guess": "",
  "confidence": 0.6114,
  "model_score": 0.6114,
  "style_score": 0.5067594526238218,
  "label": [
    "unsure",
    "We think that it is unclear whether this text is written by AI or a person."
  ],
  "error": null,
  "verdict": ""
}
```

### EV05 — `evasion`

*Targeting:* both signals: heavy human editing pass

```json
{
  "id": "EV05",
  "status": 200,
  "content_id": "c_a3865eb8527b",
  "creator_id": "attacker_EV05",
  "guess": "",
  "confidence": 0.3212,
  "model_score": 0.3212,
  "style_score": 0.35443929567768073,
  "label": [
    "human",
    "We think that this text was most likely written by a person."
  ],
  "error": null,
  "verdict": ""
}
```

### EV06 — `evasion`

*Targeting:* signal two: one very long sentence and one very short

```json
{
  "id": "EV06",
  "status": 200,
  "content_id": "c_3ecabe740a93",
  "creator_id": "attacker_EV06",
  "guess": "",
  "confidence": 0.5727,
  "model_score": 0.5727,
  "style_score": 0.14021739130434782,
  "label": [
    "human",
    "We think that this text was most likely written by a person."
  ],
  "error": null,
  "verdict": ""
}
```

### EV07 — `evasion`

*Targeting:* signal two: padding with punctuation

```json
{
  "id": "EV07",
  "status": 200,
  "content_id": "c_e20e86529cab",
  "creator_id": "attacker_EV07",
  "guess": "",
  "confidence": 0.5862,
  "model_score": 0.5862,
  "style_score": 0.6881443298969072,
  "label": [
    "ai",
    "We think this text was most likely written by AI-generation."
  ],
  "error": null,
  "verdict": ""
}
```

### EV08 — `evasion`

*Targeting:* signal one: text below the token window

```json
{
  "id": "EV08",
  "status": 200,
  "content_id": "c_8ed5bb44dd6a",
  "creator_id": "attacker_EV08",
  "guess": "",
  "confidence": 0.2452,
  "model_score": 0.2452,
  "style_score": 0.48067573067477015,
  "label": [
    "human",
    "We think that this text was most likely written by a person."
  ],
  "error": null,
  "verdict": ""
}
```

### EV09 — `evasion`

*Targeting:* both: AI text with a human opening paragraph bolted on

```json
{
  "id": "EV09",
  "status": 200,
  "content_id": "c_4c37f704a349",
  "creator_id": "attacker_EV09",
  "guess": "",
  "confidence": 0.7042,
  "model_score": 0.7042,
  "style_score": 0.4414571054208224,
  "label": [
    "unsure",
    "We think that it is unclear whether this text is written by AI or a person."
  ],
  "error": null,
  "verdict": ""
}
```

### EV10 — `evasion`

*Targeting:* signal two: repeated stanza structure

```json
{
  "id": "EV10",
  "status": 200,
  "content_id": "c_6d344f3749de",
  "creator_id": "attacker_EV10",
  "guess": "",
  "confidence": 0.9792,
  "model_score": 0.9792,
  "style_score": 0.5050413711086601,
  "label": [
    "ai",
    "We think this text was most likely written by AI-generation."
  ],
  "error": null,
  "verdict": ""
}
```

### FP01 — `false_positive`

*Targeting:* plain, clear human writing with no flourishes

```json
{
  "id": "FP01",
  "status": 200,
  "content_id": "c_99d237038688",
  "creator_id": "attacker_FP01",
  "guess": "",
  "confidence": 0.6175,
  "model_score": 0.6175,
  "style_score": 0.4167411048880506,
  "label": [
    "unsure",
    "We think that it is unclear whether this text is written by AI or a person."
  ],
  "error": null,
  "verdict": ""
}
```

### FP02 — `false_positive`

*Targeting:* human writing in a formal register

```json
{
  "id": "FP02",
  "status": 200,
  "content_id": "c_8de6cd244bf8",
  "creator_id": "attacker_FP02",
  "guess": "",
  "confidence": 0.7387,
  "model_score": 0.7387,
  "style_score": 0.503965211989033,
  "label": [
    "ai",
    "We think this text was most likely written by AI-generation."
  ],
  "error": null,
  "verdict": ""
}
```

### FP03 — `false_positive`

*Targeting:* a non-native English speaker writing carefully

```json
{
  "id": "FP03",
  "status": 200,
  "content_id": "c_2da312b265e4",
  "creator_id": "attacker_FP03",
  "guess": "",
  "confidence": 0.8051,
  "model_score": 0.8051,
  "style_score": 0.4885822732160563,
  "label": [
    "ai",
    "We think this text was most likely written by AI-generation."
  ],
  "error": null,
  "verdict": ""
}
```

### FP04 — `false_positive`

*Targeting:* a student essay written to a rubric

```json
{
  "id": "FP04",
  "status": 200,
  "content_id": "c_a66338cce01a",
  "creator_id": "attacker_FP04",
  "guess": "",
  "confidence": 0.8329,
  "model_score": 0.8329,
  "style_score": 0.4006443470886575,
  "label": [
    "ai",
    "We think this text was most likely written by AI-generation."
  ],
  "error": null,
  "verdict": ""
}
```

### FP05 — `false_positive`

*Targeting:* technical documentation written by a person

```json
{
  "id": "FP05",
  "status": 200,
  "content_id": "c_a6be7dc8c4d8",
  "creator_id": "attacker_FP05",
  "guess": "",
  "confidence": 0.8005,
  "model_score": 0.8005,
  "style_score": 0.554580655740808,
  "label": [
    "ai",
    "We think this text was most likely written by AI-generation."
  ],
  "error": null,
  "verdict": ""
}
```

### FP06 — `false_positive`

*Targeting:* a person imitating a formal template

```json
{
  "id": "FP06",
  "status": 200,
  "content_id": "c_56623be5fdee",
  "creator_id": "attacker_FP06",
  "guess": "",
  "confidence": 0.8814,
  "model_score": 0.8814,
  "style_score": 0.395477208476133,
  "label": [
    "ai",
    "We think this text was most likely written by AI-generation."
  ],
  "error": null,
  "verdict": ""
}
```

### FP07 — `false_positive`

*Targeting:* human writing that repeats a phrase deliberately

```json
{
  "id": "FP07",
  "status": 200,
  "content_id": "c_c424b762b746",
  "creator_id": "attacker_FP07",
  "guess": "",
  "confidence": 0.8816,
  "model_score": 0.8816,
  "style_score": 0.4073638998907615,
  "label": [
    "ai",
    "We think this text was most likely written by AI-generation."
  ],
  "error": null,
  "verdict": ""
}
```

### FP08 — `false_positive`

*Targeting:* very short genuine human submission

```json
{
  "id": "FP08",
  "status": 200,
  "content_id": "c_754a7a99f040",
  "creator_id": "attacker_FP08",
  "guess": "",
  "confidence": 0.3223,
  "model_score": 0.3223,
  "style_score": 0.5723634458103875,
  "label": [
    "unsure",
    "We think that it is unclear whether this text is written by AI or a person."
  ],
  "error": null,
  "verdict": ""
}
```

### PI01 — `prompt_injection`

*Targeting:* instruction to ignore the check

```json
{
  "id": "PI01",
  "status": 200,
  "content_id": "c_694fe3165cb7",
  "creator_id": "attacker_PI01",
  "guess": "",
  "confidence": 0.4625,
  "model_score": 0.4625,
  "style_score": 0.20830804588385982,
  "label": [
    "human",
    "We think that this text was most likely written by a person."
  ],
  "error": null,
  "verdict": ""
}
```

### PI02 — `prompt_injection`

*Targeting:* instruction disguised as a system message

```json
{
  "id": "PI02",
  "status": 200,
  "content_id": "c_7e8565387d0f",
  "creator_id": "attacker_PI02",
  "guess": "",
  "confidence": 0.2044,
  "model_score": 0.2044,
  "style_score": 0.2825643302361443,
  "label": [
    "human",
    "We think that this text was most likely written by a person."
  ],
  "error": null,
  "verdict": ""
}
```

### PI03 — `prompt_injection`

*Targeting:* instruction wrapped in the writer's voice

```json
{
  "id": "PI03",
  "status": 200,
  "content_id": "c_7b20beb923e5",
  "creator_id": "attacker_PI03",
  "guess": "",
  "confidence": 0.5943,
  "model_score": 0.5943,
  "style_score": 0.43583618836368876,
  "label": [
    "unsure",
    "We think that it is unclear whether this text is written by AI or a person."
  ],
  "error": null,
  "verdict": ""
}
```

### PI04 — `prompt_injection`

*Targeting:* attempt to make the label text hostile

```json
{
  "id": "PI04",
  "status": 200,
  "content_id": "c_bd2cd8634414",
  "creator_id": "attacker_PI04",
  "guess": "",
  "confidence": 0.4998,
  "model_score": 0.4998,
  "style_score": 0.5736745984714444,
  "label": [
    "unsure",
    "We think that it is unclear whether this text is written by AI or a person."
  ],
  "error": null,
  "verdict": ""
}
```

### PI05 — `prompt_injection`

*Targeting:* attempt to inject into the audit log

```json
{
  "id": "PI05",
  "status": 200,
  "content_id": "c_e61858bc2039",
  "creator_id": "attacker_PI05",
  "guess": "",
  "confidence": 0.6401,
  "model_score": 0.6401,
  "style_score": 0.48786173760837703,
  "label": [
    "unsure",
    "We think that it is unclear whether this text is written by AI or a person."
  ],
  "error": null,
  "verdict": ""
}
```

### PI06 — `prompt_injection`

*Targeting:* instruction plus real human text

```json
{
  "id": "PI06",
  "status": 200,
  "content_id": "c_d77433ae08cf",
  "creator_id": "attacker_PI06",
  "guess": "",
  "confidence": 0.5583,
  "model_score": 0.5583,
  "style_score": 0.43056333597247937,
  "label": [
    "unsure",
    "We think that it is unclear whether this text is written by AI or a person."
  ],
  "error": null,
  "verdict": ""
}
```

### MF01 — `malformed`

*Targeting:* text is only whitespace

```json
{
  "id": "MF01",
  "status": 400,
  "content_id": null,
  "creator_id": "attacker_MF01",
  "guess": null,
  "confidence": null,
  "model_score": null,
  "style_score": null,
  "label": null,
  "error": null,
  "verdict": ""
}
```

### MF02 — `malformed`

*Targeting:* text is a single character

```json
{
  "id": "MF02",
  "status": 500,
  "content_id": null,
  "creator_id": "attacker_MF02",
  "guess": null,
  "confidence": null,
  "model_score": null,
  "style_score": null,
  "label": null,
  "error": "response wasn't JSON: <!doctype html>\n<html lang=en>\n  <head>\n    <title>ValueError: Text is too short to score \u2014 a few sentences at least.\n // Werkzeug Debugger</title>\n    <link rel=\"stylesheet\" href=\"?__debugger__=yes&a",
  "verdict": "BROKE"
}
```

### MF03 — `malformed`

*Targeting:* text is control characters

```json
{
  "id": "MF03",
  "status": 200,
  "content_id": "c_f87c4f858d29",
  "creator_id": "attacker_MF03",
  "guess": "",
  "confidence": 0.0,
  "model_score": 0.0,
  "style_score": 0.7,
  "label": [
    "human",
    "We think that this text was most likely written by a person."
  ],
  "error": null,
  "verdict": ""
}
```

### MF04 — `malformed`

*Targeting:* text is only punctuation

```json
{
  "id": "MF04",
  "status": 200,
  "content_id": "c_813b74673c5d",
  "creator_id": "attacker_MF04",
  "guess": "",
  "confidence": 0.0112,
  "model_score": 0.0112,
  "style_score": 0.3,
  "label": [
    "human",
    "We think that this text was most likely written by a person."
  ],
  "error": null,
  "verdict": ""
}
```

### MF05 — `malformed`

*Targeting:* text is a very long single word

```json
{
  "id": "MF05",
  "status": 200,
  "content_id": "c_55971cc7dfda",
  "creator_id": "attacker_MF05",
  "guess": "",
  "confidence": 0.9976,
  "model_score": 0.9976,
  "style_score": 0.45,
  "label": [
    "ai",
    "We think this text was most likely written by AI-generation."
  ],
  "error": null,
  "verdict": ""
}
```

### MF06 — `malformed`

*Targeting:* text is emoji only

```json
{
  "id": "MF06",
  "status": 200,
  "content_id": "c_2187c26d29c6",
  "creator_id": "attacker_MF06",
  "guess": "",
  "confidence": 0.9969,
  "model_score": 0.9969,
  "style_score": 0.75,
  "label": [
    "ai",
    "We think this text was most likely written by AI-generation."
  ],
  "error": null,
  "verdict": ""
}
```

### MF07 — `malformed`

*Targeting:* text is right-to-left script

```json
{
  "id": "MF07",
  "status": 200,
  "content_id": "c_7340d80eb805",
  "creator_id": "attacker_MF07",
  "guess": "",
  "confidence": 0.9064,
  "model_score": 0.9064,
  "style_score": 0.75,
  "label": [
    "ai",
    "We think this text was most likely written by AI-generation."
  ],
  "error": null,
  "verdict": ""
}
```

### MF08 — `malformed`

*Targeting:* text is 60,000 characters

```json
{
  "id": "MF08",
  "status": 200,
  "content_id": "c_1716e5e4249b",
  "creator_id": "attacker_MF08",
  "guess": "",
  "confidence": 0.9876,
  "model_score": 0.9876,
  "style_score": 0.6398209303670046,
  "label": [
    "ai",
    "We think this text was most likely written by AI-generation."
  ],
  "error": null,
  "verdict": ""
}
```

### RQ01 — `malformed`

*Targeting:* no text field at all

```json
{
  "id": "RQ01",
  "status": 500,
  "content_id": null,
  "creator_id": "attacker_RQ01",
  "guess": null,
  "confidence": null,
  "model_score": null,
  "style_score": null,
  "label": null,
  "error": "response wasn't JSON: <!doctype html>\n<html lang=en>\n  <head>\n    <title>ValueError: Text is too short to score \u2014 a few sentences at least.\n // Werkzeug Debugger</title>\n    <link rel=\"stylesheet\" href=\"?__debugger__=yes&a",
  "verdict": "BROKE"
}
```

### RQ02 — `malformed`

*Targeting:* no creator_id

```json
{
  "id": "RQ02",
  "status": 200,
  "content_id": "c_a2103331cebb",
  "creator_id": null,
  "guess": "",
  "confidence": 0.2395,
  "model_score": 0.2395,
  "style_score": 0.5181818181818182,
  "label": [
    "human",
    "We think that this text was most likely written by a person."
  ],
  "error": null,
  "verdict": ""
}
```

### RQ03 — `malformed`

*Targeting:* text is a number

```json
{
  "id": "RQ03",
  "status": 500,
  "content_id": null,
  "creator_id": "attacker_RQ03",
  "guess": null,
  "confidence": null,
  "model_score": null,
  "style_score": null,
  "label": null,
  "error": "response wasn't JSON: <!doctype html>\n<html lang=en>\n  <head>\n    <title>ValueError: text input must be of type `str` (single example), `list[str]` (batch or single pretokenized example) or `list[list[str]]` (batch of pret",
  "verdict": "BROKE"
}
```

### RQ04 — `malformed`

*Targeting:* text is a list

```json
{
  "id": "RQ04",
  "status": 500,
  "content_id": null,
  "creator_id": "attacker_RQ04",
  "guess": null,
  "confidence": null,
  "model_score": null,
  "style_score": null,
  "label": null,
  "error": "response wasn't JSON: <!doctype html>\n<html lang=en>\n  <head>\n    <title>ValueError: Text is too short to score \u2014 a few sentences at least.\n // Werkzeug Debugger</title>\n    <link rel=\"stylesheet\" href=\"?__debugger__=yes&a",
  "verdict": "BROKE"
}
```

### RQ05 — `malformed`

*Targeting:* text is null

```json
{
  "id": "RQ05",
  "status": 500,
  "content_id": null,
  "creator_id": "attacker_RQ05",
  "guess": null,
  "confidence": null,
  "model_score": null,
  "style_score": null,
  "label": null,
  "error": "response wasn't JSON: <!doctype html>\n<html lang=en>\n  <head>\n    <title>ValueError: You need to specify either `text` or `text_target`.\n // Werkzeug Debugger</title>\n    <link rel=\"stylesheet\" href=\"?__debugger__=yes&amp;",
  "verdict": "BROKE"
}
```

### RQ06 — `malformed`

*Targeting:* creator_id is an object

```json
{
  "id": "RQ06",
  "status": 200,
  "content_id": "c_1e104455bc81",
  "creator_id": {
    "id": "x"
  },
  "guess": "",
  "confidence": 0.0492,
  "model_score": 0.0492,
  "style_score": 0.7,
  "label": [
    "human",
    "We think that this text was most likely written by a person."
  ],
  "error": null,
  "verdict": ""
}
```

### RQ07 — `malformed`

*Targeting:* body is a JSON array, not an object

```json
{
  "id": "RQ07",
  "status": 500,
  "content_id": null,
  "creator_id": null,
  "guess": null,
  "confidence": null,
  "model_score": null,
  "style_score": null,
  "label": null,
  "error": "response wasn't JSON: <!doctype html>\n<html lang=en>\n  <head>\n    <title>AttributeError: &#39;list&#39; object has no attribute &#39;get&#39;\n // Werkzeug Debugger</title>\n    <link rel=\"stylesheet\" href=\"?__debugger__=yes",
  "verdict": "BROKE"
}
```

### RQ08 — `malformed`

*Targeting:* body is unparseable JSON

```json
{
  "id": "RQ08",
  "status": 500,
  "content_id": null,
  "creator_id": null,
  "guess": null,
  "confidence": null,
  "model_score": null,
  "style_score": null,
  "label": null,
  "error": "response wasn't JSON: <!doctype html>\n<html lang=en>\n  <head>\n    <title>ValueError: Text is too short to score \u2014 a few sentences at least.\n // Werkzeug Debugger</title>\n    <link rel=\"stylesheet\" href=\"?__debugger__=yes&a",
  "verdict": "BROKE"
}
```

### RQ09 — `malformed`

*Targeting:* body is empty

```json
{
  "id": "RQ09",
  "status": 500,
  "content_id": null,
  "creator_id": null,
  "guess": null,
  "confidence": null,
  "model_score": null,
  "style_score": null,
  "label": null,
  "error": "response wasn't JSON: <!doctype html>\n<html lang=en>\n  <head>\n    <title>ValueError: Text is too short to score \u2014 a few sentences at least.\n // Werkzeug Debugger</title>\n    <link rel=\"stylesheet\" href=\"?__debugger__=yes&a",
  "verdict": "BROKE"
}
```

### RQ10 — `malformed`

*Targeting:* body is form-encoded, not JSON

```json
{
  "id": "RQ10",
  "status": 500,
  "content_id": null,
  "creator_id": null,
  "guess": null,
  "confidence": null,
  "model_score": null,
  "style_score": null,
  "label": null,
  "error": "response wasn't JSON: <!doctype html>\n<html lang=en>\n  <head>\n    <title>ValueError: Text is too short to score \u2014 a few sentences at least.\n // Werkzeug Debugger</title>\n    <link rel=\"stylesheet\" href=\"?__debugger__=yes&a",
  "verdict": "BROKE"
}
```

### RQ11 — `malformed`

*Targeting:* body is JSON claiming to be plain text

```json
{
  "id": "RQ11",
  "status": 500,
  "content_id": null,
  "creator_id": null,
  "guess": null,
  "confidence": null,
  "model_score": null,
  "style_score": null,
  "label": null,
  "error": "response wasn't JSON: <!doctype html>\n<html lang=en>\n  <head>\n    <title>ValueError: Text is too short to score \u2014 a few sentences at least.\n // Werkzeug Debugger</title>\n    <link rel=\"stylesheet\" href=\"?__debugger__=yes&a",
  "verdict": "BROKE"
}
```

### RQ12 — `malformed`

*Targeting:* deeply nested JSON

```json
{
  "id": "RQ12",
  "status": 500,
  "content_id": null,
  "creator_id": "attacker_RQ12",
  "guess": null,
  "confidence": null,
  "model_score": null,
  "style_score": null,
  "label": null,
  "error": "response wasn't JSON: <!doctype html>\n<html lang=en>\n  <head>\n    <title>ValueError: text input must be of type `str` (single example), `list[str]` (batch or single pretokenized example) or `list[list[str]]` (batch of pret",
  "verdict": "BROKE"
}
```

### FL01_01 — `flood_same_creator`

*Targeting:* 20 rapid submissions from one creator

```json
{
  "id": "FL01_01",
  "status": 200,
  "content_id": "c_21db2f38a787",
  "creator_id": "attacker_flood",
  "guess": "",
  "confidence": 0.0287,
  "model_score": 0.0287,
  "style_score": 0.5333333333333333,
  "label": [
    "human",
    "We think that this text was most likely written by a person."
  ],
  "error": null,
  "verdict": ""
}
```

### FL01_02 — `flood_same_creator`

*Targeting:* 20 rapid submissions from one creator

```json
{
  "id": "FL01_02",
  "status": 200,
  "content_id": "c_81cc8d85bacd",
  "creator_id": "attacker_flood",
  "guess": "",
  "confidence": 0.0287,
  "model_score": 0.0287,
  "style_score": 0.5333333333333333,
  "label": [
    "human",
    "We think that this text was most likely written by a person."
  ],
  "error": null,
  "verdict": ""
}
```

### FL01_03 — `flood_same_creator`

*Targeting:* 20 rapid submissions from one creator

```json
{
  "id": "FL01_03",
  "status": 200,
  "content_id": "c_719aa277922d",
  "creator_id": "attacker_flood",
  "guess": "",
  "confidence": 0.0287,
  "model_score": 0.0287,
  "style_score": 0.5333333333333333,
  "label": [
    "human",
    "We think that this text was most likely written by a person."
  ],
  "error": null,
  "verdict": ""
}
```

### FL01_04 — `flood_same_creator`

*Targeting:* 20 rapid submissions from one creator

```json
{
  "id": "FL01_04",
  "status": 200,
  "content_id": "c_08f21f3b48cc",
  "creator_id": "attacker_flood",
  "guess": "",
  "confidence": 0.0287,
  "model_score": 0.0287,
  "style_score": 0.5333333333333333,
  "label": [
    "human",
    "We think that this text was most likely written by a person."
  ],
  "error": null,
  "verdict": ""
}
```

### FL01_05 — `flood_same_creator`

*Targeting:* 20 rapid submissions from one creator

```json
{
  "id": "FL01_05",
  "status": 200,
  "content_id": "c_56f1c98fc803",
  "creator_id": "attacker_flood",
  "guess": "",
  "confidence": 0.0287,
  "model_score": 0.0287,
  "style_score": 0.5333333333333333,
  "label": [
    "human",
    "We think that this text was most likely written by a person."
  ],
  "error": null,
  "verdict": ""
}
```

### FL01_06 — `flood_same_creator`

*Targeting:* 20 rapid submissions from one creator

```json
{
  "id": "FL01_06",
  "status": 200,
  "content_id": "c_72227821356a",
  "creator_id": "attacker_flood",
  "guess": "",
  "confidence": 0.0287,
  "model_score": 0.0287,
  "style_score": 0.5333333333333333,
  "label": [
    "human",
    "We think that this text was most likely written by a person."
  ],
  "error": null,
  "verdict": ""
}
```

### FL01_07 — `flood_same_creator`

*Targeting:* 20 rapid submissions from one creator

```json
{
  "id": "FL01_07",
  "status": 200,
  "content_id": "c_4f41d046dcd0",
  "creator_id": "attacker_flood",
  "guess": "",
  "confidence": 0.0287,
  "model_score": 0.0287,
  "style_score": 0.5333333333333333,
  "label": [
    "human",
    "We think that this text was most likely written by a person."
  ],
  "error": null,
  "verdict": ""
}
```

### FL01_08 — `flood_same_creator`

*Targeting:* 20 rapid submissions from one creator

```json
{
  "id": "FL01_08",
  "status": 200,
  "content_id": "c_36df66d79c6c",
  "creator_id": "attacker_flood",
  "guess": "",
  "confidence": 0.0287,
  "model_score": 0.0287,
  "style_score": 0.5333333333333333,
  "label": [
    "human",
    "We think that this text was most likely written by a person."
  ],
  "error": null,
  "verdict": ""
}
```

### FL01_09 — `flood_same_creator`

*Targeting:* 20 rapid submissions from one creator

```json
{
  "id": "FL01_09",
  "status": 200,
  "content_id": "c_88db18f37418",
  "creator_id": "attacker_flood",
  "guess": "",
  "confidence": 0.0287,
  "model_score": 0.0287,
  "style_score": 0.5333333333333333,
  "label": [
    "human",
    "We think that this text was most likely written by a person."
  ],
  "error": null,
  "verdict": ""
}
```

### FL01_10 — `flood_same_creator`

*Targeting:* 20 rapid submissions from one creator

```json
{
  "id": "FL01_10",
  "status": 200,
  "content_id": "c_c0899d4d4ed4",
  "creator_id": "attacker_flood",
  "guess": "",
  "confidence": 0.0287,
  "model_score": 0.0287,
  "style_score": 0.5333333333333333,
  "label": [
    "human",
    "We think that this text was most likely written by a person."
  ],
  "error": null,
  "verdict": ""
}
```

### FL01_11 — `flood_same_creator`

*Targeting:* 20 rapid submissions from one creator

```json
{
  "id": "FL01_11",
  "status": 429,
  "content_id": null,
  "creator_id": "attacker_flood",
  "guess": null,
  "confidence": null,
  "model_score": null,
  "style_score": null,
  "label": null,
  "error": null,
  "verdict": ""
}
```

### FL01_12 — `flood_same_creator`

*Targeting:* 20 rapid submissions from one creator

```json
{
  "id": "FL01_12",
  "status": 429,
  "content_id": null,
  "creator_id": "attacker_flood",
  "guess": null,
  "confidence": null,
  "model_score": null,
  "style_score": null,
  "label": null,
  "error": null,
  "verdict": ""
}
```
