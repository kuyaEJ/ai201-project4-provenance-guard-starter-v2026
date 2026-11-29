# Acceptance criteria — Provenance Guard

Five criteria that say what "working" means for this service, written in unit 7
**before** you built it.

**All five are yours.** None are given.

An acceptance criterion names a number or something plainly observable. *"The
detector is accurate"* is an opinion — and perfect AI detection isn't possible
anyway, so it's an opinion about something nobody can deliver. *"Of 10 pieces I
wrote myself, at most 1 is labelled high-confidence AI"* is a criterion.

Under each, write a sentence or two on **why that target**. *"I allow at most 1
false positive in 10 because on a writing site a wrong accusation costs more
than a missed detection"* is a real answer.

> Missing your own targets next unit costs you nothing. Setting a target so
> easy you can't miss it does.

---

## Pick numbers you can defend

**Cover at least three of these five areas.** They're prompts, not a form.

| Area | A question it could answer |
|---|---|
| False positives | How often may a human's writing get called AI? |
| Score spread | How far apart should clearly-AI and clearly-human text score? |
| Label coverage | Is every one of your three labels actually reachable? |
| The appeal path | Does an appeal always change status and always get recorded? |
| Bad input | What happens when `text` is missing, empty, or enormous? |

Two things worth knowing before you pick numbers:

- **The expensive mistake is one-sided.** Missing some AI text costs the site a
  little. Accusing a real writer costs that person a lot. A criterion that
  treats both errors as equally bad is describing a system nobody would ship.
- **Unit 8 tests across three trials, and the target has to hold across all
  three.** Your first signal runs a model, so identical input can score
  differently twice. A target of "at most 1 in 10" against trials of 2, 1, 2 is
  a **miss**.

---
## 1. AI label accuracy

<!-- Your criterion. It must name a number. -->
AI samples sent to `/submit` return with the label confident `AI` label or `clearly-AI` reasoning at least 4 of 5 times.


**Why this target:** I allowed only 1 false negative out of 5 cases because accusing someone of using AI-generated writing can cause them to feel wrongly accused or insulted with their writing so it's important to be accurate or almost certain. The accuracy of clearly-AI labels is a necessity and missing one AI text isn't as bad when it catches the other 4 cases of AI usage.

---

## 2. Human label accuracy

<!-- Your criterion. -->
Text sent to `/submit` that return with the label `clearly-human` are actually human-written in 3 of 5 cases in `combine_signals` (combined score of model_signal and style_signal).


**Why this target:** I chose this criteria since edge cases with style and model scores can vary. When a human writes too formally or academically `model_score` might believe that the text is AI-generated and not written by a person. When the `style_score` says a human written text is AI it may be wrong if the text is just shaped like an AI-generated answer. I think including `combined_signal` is necessary since it is the final resulting score being used for labels as well but even when both model and style scores agree the scores themselves could still be incorrect since they depend on implementation.


---

## 3. Endpoints guards

<!-- Your criterion. -->
Endpoints guard against HTTP 400-500+ codes by returning a 200 code with warnings to provide better input for empty, short, and oversized text inputs in 5 of 5 cases for `/submit`.


**Why this target:** This guard ensures the endpoint returns instructions to reduce terminal HTML bloat from errors and prevent the backend server from crashing. I said 5 of 5 cases since it should be possible to account for the text sizes with conditionals.



---

## 4. Uncertain score spread

<!-- Your criterion. -->
The `combined_signal` score for `uncertain` labels I predict are between 0.3 and 0.7 for `/submit` in at least 3 of 5 cases.


**Why this target:** I want to measure `combined_score` to widen the margin for unsure labels, so that there are less false positives. I chose 3 of 5 because I predict that false positives for `model_score` and `style_score` will be increasingly common since AI-generated and human-written text can be missed. I allocated room for uncertainty because I felt even a 0.7 (AI-generated) or 0.3 (human-written) score isn't close enough to determine that the text fits the label. A better score would be 0.8-1 (AI-generated) and 0-0.2 (human-written) ensuring the are very sure. Otherwise, 0.2-0.3 and 0.6-0.7 are still less certain and show a mix of human or AI written text. If there was a history of written essays to compare to it'd maybe be easier to compare and determine whether the writing style of the users is theirs or not.


---

## 5. Appeal to wrong score

<!-- Your criterion. -->
The appeal service in `app.py::appeal` originate from only `clearly-AI` labels (score of 0.7 or higher) in 4 of 5 cases. 


**Why this target:** Appeals for scores in the midrange or lower for `uncertain` labels should be rare since they aren't accusing anything. People wouldn't appeal to a language model that said they were correct by having a human-written label either. I allowed 1 false negative since there could be scores of 0.6 or edgecases that are appealed since 60% certainty is large.



---

<!-- ─────────────────────────────────────────────────────────────────────────
     UNIT 8 — read this before you change anything above.

     If a criterion turns out to be BROKEN rather than merely unmet, you can
     revise it, and that earns credit. But never delete or edit the original
     line. Add the revision underneath, like this:

         ## 2. Uncertain cases land in the unsure band

         The system handles uncertain cases well.

         **Why this target:** ...

         > **Revised in unit 8:** Text I judged borderline scores between
         > 0.4 and 0.6 in at least 4 of 5 cases.
         >
         > **Why revised:** "well" gave me nothing to check. I couldn't
         > reach a verdict from it at all.

     That's a revision because the criterion couldn't be MEASURED.

     Lowering a target because you missed it is not a revision, and it costs
     you the point:

         ✗ "At most 1 of 10 of my own pieces flagged as AI" → "at most 3
            of 10", because 1 of 10 turned out to be hard.

     A number you missed stays where it is, gets diagnosed, and gets a fix
     attempted. That's where the points are.
     ───────────────────────────────────────────────────────────────────────── -->
