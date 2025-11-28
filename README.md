# Reasoning-Conflict Training Signal for LLMs

This repo records and structures a simple but (potentially) high‑leverage idea:

> **Don’t just train language models on correct answers.  
> Train them on the places where their own reasoning breaks.**

Instead of silently smoothing over contradictions inside chain‑of‑thought,
we make the model **emit a short diagnostic** (a “conflict token”) whenever
its reasoning clashes with itself. We then **reuse those diagnostics as
training signal** to push the model toward *global coherence*, not just
next‑token plausibility.

This repo is a concept+prototype scaffold, not a finished system. It’s meant
to be something you can point at and say: *“Here is the idea, in one place.”*

## Core idea

Current LLMs:
- optimize for next‑token prediction and preference scores,
- produce chain‑of‑thought that *looks* coherent,
- but are **never explicitly trained** to notice when their own logic
  contradicts itself.

Humans, especially good scientists and mathematicians, do something different:
- they notice when “something is off,”
- a single contradiction can collapse an entire argument,
- they treat those moments as **signals that the model of the problem
  is insufficient**.

The proposal here is to give LLMs a weak analogue of that ability.

### Minimal loop

1. On a problem, the model outputs three sections:
   - `REASONING:` step‑by‑step explanation.
   - `CONFLICTS:` a short list of contradictions / weak assumptions it can see in its own reasoning.
   - `ANSWER:` final answer.

2. We run this on tasks where correctness is auto‑checkable (e.g. math problems).

3. We store tuples: `(problem, reasoning, conflicts, answer, correctness)`.

4. We fine‑tune the model so that:
   - wrong answers tend to come with **non‑empty, informative `CONFLICTS:`**,
   - correct answers tend to come with **empty or trivial `CONFLICTS:`**.

5. At inference time, we can:
   - use non‑empty `CONFLICTS:` as a trigger to **retry / clarify / escalate**,
   - or simply use their presence as a **“don’t trust this” signal**.

The hypothesis: this gives the model a **gradient for global coherence**, and
over time teaches it to recognize *patterns of fragile reasoning* — a kind
of proto‑intuition.

## Repo contents

- `docs/proposal.md`  
  Conceptual description of the method and motivation, written like a short position paper.

- `docs/prototype_experiments.md`  
  Sketch of a minimal experiment: small model + math word problems.

- `docs/related_work.md`  
  Short notes on how this differs from self‑consistency, critic models, and verifier‑based approaches.

- `examples/prompt_examples.md`  
  Example prompts and expected `REASONING / CONFLICTS / ANSWER` structure.

- `src/toy_math_prototype.py`  
  A **stub** showing how you might script the data‑generation and evaluation loop.

This is intentionally lightweight. It can be:
- a seed for a real implementation,
- a concept artifact to show to researchers / students,
- a timestamped record of the idea.
