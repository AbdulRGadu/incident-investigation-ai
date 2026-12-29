"""Deterministic defensive triage for fabricated case-event fixtures."""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from collections import defaultdict
import json
from pathlib import Path

SEVERITY = {"informational": 0, "low": 1, "medium": 2, "high": 3}


@dataclass(frozen=True)
class Event:
    case_id: str
    event_id: str
    timestamp: str
    severity: str
    description: str

    def __post_init__(self) -> None:
        if not self.case_id or not self.event_id or not self.description:
            raise ValueError("case_id, event_id and description are required")
        if self.severity not in SEVERITY:
            raise ValueError("invalid severity")
        if self.time.utcoffset() is None or self.time.utcoffset().total_seconds() != 0:
            raise ValueError("timestamps must specify UTC")

    @property
    def time(self) -> datetime:
        return datetime.fromisoformat(self.timestamp.replace("Z", "+00:00"))


def investigate(events: list[Event]) -> list[dict]:
    cases: dict[str, list[Event]] = defaultdict(list)
    seen: set[str] = set()
    for event in events:
        if event.event_id in seen:
            raise ValueError(f"duplicate event ID: {event.event_id}")
        seen.add(event.event_id)
        cases[event.case_id].append(event)

    findings = []
    for case_id, group in sorted(cases.items()):
        ordered = sorted(group, key=lambda event: (event.time, event.event_id))
        decision = max(ordered, key=lambda event: SEVERITY[event.severity])
        evidence = [event.event_id for event in ordered if SEVERITY[event.severity] >= 2]
        findings.append({
            "case_id": case_id,
            "suggested_priority": decision.severity,
            "status": "awaiting_human_review",
            "evidence_ids": evidence or [decision.event_id],
            "timeline": [
                {"event_id": event.event_id, "timestamp": event.timestamp,
                 "severity": event.severity, "description": event.description}
                for event in ordered
            ],
        })
    return findings


def load_events(path: Path) -> list[Event]:
    return [Event(**record) for record in json.loads(path.read_text())]


if __name__ == "__main__":
    fixtures = Path(__file__).with_name("synthetic_events.json")
    print(json.dumps(investigate(load_events(fixtures)), indent=2))
