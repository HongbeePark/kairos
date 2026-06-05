# Eval demo

A minimal, runnable demonstration of how Kairos scores a response against a human expectation range.

This demo is synthetic. The scenarios and expectation ranges in `scenarios.json` are made up to show the format, and `evaluate.py` uses placeholder dimension scores so it runs without any model or API. The real evaluation uses calibrated LLM judges and a scoring rubric that are not included in this repository.

## Run

```bash
python evaluate.py
```

## What it shows

For each scenario, the demo prints a score per social dimension (hierarchy sensitivity, agency scope, directness), the expected range for that dimension, and whether the response falls inside it. The point is the structure: appropriateness is judged as fit to a context-sensitive range, not as a match to a single correct answer.
