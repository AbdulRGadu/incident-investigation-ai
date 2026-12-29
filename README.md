# Incident Investigation AI

**In development • v0.1 deterministic prototype**

A defensive incident-investigation starter for correlating synthetic security alerts into evidence-backed timelines, with a planned AI-assisted analyst interface. The current implementation uses transparent rules rather than an LLM. It never connects to live systems, scans networks, or performs remediation.

## Run

Python 3.11+ with no third-party dependencies:

```sh
python investigation.py
python -m unittest discover -s tests -v
```

## Current scope

- Validates and orders synthetic alert events, using an explicit UTC timestamp.
- Groups events by synthetic case identifier and produces a structured timeline.
- Escalates cases when related events include multiple severity levels, recording the specific event IDs used for the decision.
- Emits deterministic JSON summaries for human analyst review; no automatic response actions.

## Next milestones

1. Evidence source adapters with schema validation and dataset versioning.
2. Case persistence and human-review audit history.
3. Evidence-constrained AI summarization, with citation checks and evaluation against deterministic evidence and synthetic fixtures.

## Safety and provenance

Example inputs are entirely fabricated, contain no real identities, and are not obtained from external systems. All severity outcomes are triage suggestions for human review.
