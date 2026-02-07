
from qdrant_client.http.models import ScoredPoint


def build_rag_context(incident, similar_results: list[ScoredPoint]) -> str:
    history = "\n\n".join(
        f"- {r.payload.get('summary', '')}"
        for r in similar_results
        if r.payload
    )

    return f"""
CURRENT INCIDENT
================
{incident.text}

SIMILAR PAST INCIDENTS
=====================
{history}

You are a senior Site Reliability Engineer.
""".strip()
