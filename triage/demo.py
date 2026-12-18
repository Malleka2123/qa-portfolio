"""A synthetic, offline example of release triage evidence checks."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Evidence:
    ready: bool | None = None
    peer_passed: bool = False
    event_renamed: bool = False
    behavior_passed: bool | None = None


def recommend(run: Evidence) -> str:
    if run.ready is False and run.peer_passed and run.behavior_passed is None:
        return "Check the lab"
    if (run.ready is True and run.peer_passed and run.event_renamed
            and run.behavior_passed is True):
        return "Review the log check"
    return "Request human review"


if __name__ == "__main__":
    examples = {
        "Log change": Evidence(True, True, True, True),
        "Device offline": Evidence(False, True),
        "Missing evidence": Evidence(ready=True),
    }
    for name, evidence in examples.items():
        print(name, "->", recommend(evidence))
