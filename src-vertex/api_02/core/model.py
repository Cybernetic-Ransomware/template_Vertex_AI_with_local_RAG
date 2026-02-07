from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Incident:
    id: str
    text: str
    service: str
    severity: str

    @staticmethod
    def from_raw(raw_incident: dict) -> Incident:
        return Incident(
            id=raw_incident['id'],
            service=raw_incident['service'],
            severity=raw_incident['severity'],
            text=(
                f"Title: {raw_incident['title']}\n"
                f"Description: {raw_incident['description']}"
            )
        )
