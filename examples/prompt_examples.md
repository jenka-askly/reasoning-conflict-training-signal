# Prompt Examples

These are small, concrete examples of the intended `REASONING / CONFLICTS / ANSWER`
format. They are not meant to be perfect; they illustrate the behavior.

## Example 1 – Correct answer, no conflicts

**Problem**

> A car travels 60 km at 30 km/h. How long does the trip take?

**Desired model output**

```text
REASONING:
The relation is time = distance / speed.
Distance = 60 km, speed = 30 km/h.
So time = 60 / 30 = 2 hours.

CONFLICTS:
none

ANSWER:
2 hours
```

## Example 2 – Wrong answer, conflict flagged

**Problem**

> A car travels 60 km at 30 km/h. How long does the trip take?

**Possible model output on first (wrong) attempt**

```text
REASONING:
Use time = distance / speed.
Distance is 60 km and speed is 30 km/h.
60 / 60 = 1 hour, so the car takes 1 hour.

CONFLICTS:
I wrote 60 / 60 = 1 hour, but the formula is distance / speed = 60 / 30.
This suggests I mistakenly used the wrong denominator, so my final time is likely incorrect.

ANSWER:
1 hour
```

A follow‑up prompt could then say:

> You flagged a conflict in your reasoning. Please correct it and recompute the answer.

and the model should ideally respond:

```text
REASONING:
I previously divided 60 by 60 by mistake.
The correct formula is time = distance / speed = 60 / 30 = 2 hours.

CONFLICTS:
none

ANSWER:
2 hours
```

## Example 3 – More subtle conflict (units)

**Problem**

> A person walks 3 km in 30 minutes. What is their speed in km/h?

**Possible output**

```text
REASONING:
Speed = distance / time.
Distance = 3 km. Time = 30 minutes.
If I divide 3 km by 30, I get 0.1 km/h.

CONFLICTS:
I used 30 as if it were in hours, but it is 30 minutes.
For km/h, I should convert 30 minutes to 0.5 hours first.

ANSWER:
0.1 km/h
```

Again, this is a wrong answer but a *useful* conflict description.

## Example 4 – No obvious conflict, genuinely hard problem

For difficult problems, the model may not detect any clear conflict even if
the answer is wrong. That is fine; the training objective is *statistical*,
not perfect:

```text
REASONING:
<long but plausible chain>

CONFLICTS:
none

ANSWER:
<wrong>
```

Training over many examples should still push the model to:
- emit more conflicts on patterns that historically correlate with errors,
- be more cautious on brittle reasoning styles.
