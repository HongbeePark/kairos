# Kairos

A framework for evaluating socially situated appropriateness in AI advice.

Large language models give advice in many languages, but they do not reliably adapt to the social expectations embedded in different cultural contexts. Most evaluation of AI advice looks at general response quality, safety, or preference, which can miss whether a response is appropriate within a specific relational and cultural setting. Kairos treats socially situated appropriateness as a distinct evaluation target.

Rather than assuming a single correct answer, Kairos uses human expectation ranges to assess whether a model's response aligns with context-sensitive expectations. It combines scenario-based prompting, social cue variation, participant elicitation, and axis-based analysis along dimensions such as hierarchy sensitivity, agency scope, and directness. The framework was instantiated across two domains, workplace and healthcare, in English and Korean, and used to compare several frontier models.

## Why this exists

A response can look fluent and polite while quietly defaulting to one culture's assumptions about how advice should be given. Surface form varies across models, but the underlying behavioral defaults often do not, which produces mismatches with culturally situated expectations. Kairos measures that gap directly instead of inferring it from generic quality scores.

## What is in this repository

- `docs/framework.md`: the conceptual framework, at the level described in the paper.
- `eval/`: a small runnable demo showing how a response is scored against an expectation range, using synthetic example data.
- `CITATION.cff`: how to cite the paper.

## What is not here, by design

Kairos is the academic foundation of ongoing work. To keep that work protected, this repository contains only the conceptual framework and a synthetic demonstration. It does not include the participant data, the calibrated judge prompts, the scoring rubric, the model steering procedure, or the evaluation dashboard. Quantitative findings live in the paper.

## Paper

"Whose Expectations Do LLMs Follow? Evaluating Socially Situated Appropriateness in AI Advice" (under review, AIES 2026). A link will be added when the paper is public.

## Provenance

Developed during the IDEP program at Harvard MDE.

## License

CC BY-NC-ND 4.0. You may read and cite this work with attribution. Commercial use and derivative works are not permitted. See [LICENSE](LICENSE).
