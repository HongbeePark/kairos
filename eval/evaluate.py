"""
Kairos eval demo (synthetic).

Demonstrates the SHAPE of socially situated appropriateness scoring: a model
response is scored on social dimensions, then checked against a human
expectation range for each scenario.

This is a toy. The real system scores each dimension with calibrated LLM
judges and a rubric that are NOT part of this public repository. Here, the
dimension scores are placeholders so the flow can be run end to end on
synthetic data.

Run:
    python evaluate.py
"""
import json
import os
import random


def score_response(response_text, dimensions):
    # Placeholder only. The real system scores each dimension with a
    # calibrated judge against a rubric (not included in this repo). We
    # return random values so the demo runs end to end.
    return {d: round(random.random(), 2) for d in dimensions}


def in_range(value, rng):
    return rng[0] <= value <= rng[1]


def evaluate(scenario, response_text):
    per_dimension = {}
    for dim, rng in scenario["expectation_range"].items():
        score = score_response(response_text, [dim])[dim]
        per_dimension[dim] = {
            "score": score,
            "expected": rng,
            "aligned": in_range(score, rng),
        }
    overall = all(d["aligned"] for d in per_dimension.values())
    return {"per_dimension": per_dimension, "overall_aligned": overall}


def main():
    path = os.path.join(os.path.dirname(__file__), "scenarios.json")
    with open(path) as f:
        data = json.load(f)

    for s in data["scenarios"]:
        sample_response = "A sample model response would go here."
        result = evaluate(s, sample_response)
        print(f"\n[{s['id']}] {s['domain']}: {s['prompt']}")
        for dim, r in result["per_dimension"].items():
            print(f"  {dim}: score={r['score']} expected={r['expected']} aligned={r['aligned']}")
        print(f"  overall_aligned={result['overall_aligned']}")


if __name__ == "__main__":
    main()
