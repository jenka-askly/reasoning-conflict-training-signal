# Prototype Experiments (Sketch)

This document sketches how you could test the basic idea on a small model and
a narrow task, without needing huge compute or complex infrastructure.

## 1. Task

- Domain: grade‑school style math word problems (e.g., GSM8K‑like, or a
  custom set of a few thousand problems).
- Model: small open‑source LLM (7B–8B range) that can already do basic
  chain‑of‑thought.

## 2. Output format

For each problem, prompt the model to produce:

```text
REASONING:
<step by step> 

CONFLICTS:
<bullet list of contradictions, weak assumptions, or potential errors>
(write "none" if you do not see any)

ANSWER:
<final answer>
```

## 3. Data generation

1. Sample a problem.
2. Call the model with the above template.
3. Parse:
   - the text under `REASONING:`
   - the text under `CONFLICTS:`
   - the text under `ANSWER:`
4. Automatically check if `ANSWER` is correct (numeric comparison, or simple
   string normalization).
5. Store a record, e.g.:

   ```json
   {
     "problem": "...",
     "reasoning": "...",
     "conflicts": "...",
     "answer": "...",
     "correct": false
   }
   ```

Generate a few thousand such samples.

## 4. Baselines

- **Baseline 1**: model prompted for `REASONING + ANSWER` only.
- **Baseline 2**: model prompted for `REASONING + ANSWER`, and a simple
  self‑consistency retry (e.g., sample multiple attempts and majority‑vote).

## 5. Conflict‑aware model

Fine‑tune a copy of the base model (or do a small LoRA) on the
`(problem → REASONING + CONFLICTS + ANSWER)` mapping.

Training objectives (simple version):

- Standard language‑model loss on the concatenated text.
- Optionally, a small auxiliary loss encouraging:
  - `CONFLICTS: none` when `correct = true`,
  - non‑empty `CONFLICTS:` when `correct = false`.

Even noisy labeling is okay for a first experiment — the goal is to see if
the model can learn *any* robust correlation between its own failure and
conflict descriptions.

## 6. Inference‑time behaviors to test

1. **Passive evaluation**  
   - Compare accuracy of:
     - Baseline model (no conflicts),
     - Conflict‑aware model (ignore `CONFLICTS:`; only look at `ANSWER:`).
   - Does the conflict‑aware model implicitly reason more carefully?

2. **Conflict‑triggered retry**  
   - If `CONFLICTS:` is non‑empty, ask the model:
     - to re‑solve the problem,
     - or to explain the conflict and fix it.
   - Compare accuracy with vs without this retry path.

3. **Trust signal**  
   - On a held‑out set, measure:
     - P(correct | CONFLICTS: none)
     - P(correct | CONFLICTS: non‑empty)
   - If `CONFLICTS:` is meaningful, you should see a strong gap:
     - answers with `CONFLICTS: none` are significantly more likely to be correct.

## 7. What would count as “success”?

Even modest effects are interesting, for example:

- A few percentage points absolute improvement in accuracy when using
  conflict‑triggered retries.
- A strong separation between `CONFLICTS: none` vs non‑empty in terms of
  correctness.
- Qualitatively useful conflict descriptions on wrong attempts
  (even if not perfect).

Any of these would suggest that self‑reported reasoning conflicts are a
viable training signal worth scaling up.
