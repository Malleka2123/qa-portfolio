# Malleka Mohammad · Quality engineering portfolio

Open [the workflow demo](https://malleka2123.github.io/qa-portfolio/workflow.html) or `workflow.html` in a browser to explore five projects and compare three simulated failure investigations. No build, credentials or external services are required.

## Try the decision logic

Run from this repository with Python 3.10 or newer.

```sh
python3 triage/demo.py
python3 -m unittest discover -s triage -v
```

The sample uses synthetic observations and deterministic rules. It illustrates one decision step in a larger agent workflow. It contains no employer source, device identifiers, logs or live AI calls.

| Observation | Recommendation |
| --- | --- |
| The device failed preflight and a peer passed | Check the lab |
| The event changed names and behavior still passes | Review the log check |
| Evidence is missing or contradictory | Request human review |

A passing peer alone cannot rule out a device-specific bug. No branch approves a release automatically.

[LinkedIn](https://www.linkedin.com/in/malleka-mohammad)
