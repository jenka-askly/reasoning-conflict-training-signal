# Related Work (Short Notes)

This idea overlaps with, but is distinct from, several existing lines of work.

## Chain‑of‑thought (CoT)

Chain‑of‑thought prompting and training teaches models to emit step‑by‑step
reasoning. However:

- CoT alone does **not** require the model to recognize when its own chain
  is inconsistent.
- The model is trained to produce plausible explanations, not to critique
  them.

Here, we explicitly add a **critique channel** (`CONFLICTS:`) and train the
model to use it.

## Self‑consistency

Self‑consistency methods sample multiple CoTs and pick the most common
answer. This can improve robustness but:

- hides conflicts (you only see the final majority answer),
- does not produce a structured explanation of *why* certain chains failed.

Our approach aims to surface and train on those failure patterns.

## Critic / debate models

Some approaches use a **separate critic model** or a debate setup where:
- one model proposes,
- another criticizes.

This can be powerful but is more complex operationally. In contrast:

- we first focus on teaching the **same model** to flag its own conflicts,
- using that as supervised signal.

Critic models could still be layered on top to refine `CONFLICTS:` labels.

## Verifiers and external tools

There is also work on:
- program verifiers,
- type checkers,
- SMT solvers,
- unit checkers,
- execution‑based verifiers for code.

These can provide **excellent labels** for conflicts (e.g., “type mismatch
here,” “unit inconsistency,” “failing test case”). Our proposal is
compatible with these:

- verifiers can be used to auto‑generate high‑quality `CONFLICTS:` targets,
- which the model learns to imitate in its own introspective channel.

## Summary

The central novelty here is not “reasoning” or “criticism” per se, but:

- using **model‑generated internal conflicts** as a first‑class training
  signal,
- aiming for a gradient toward **global coherence**, not just token‑level
  plausibility or external correctness.
