from .core import (
    Incident,
    build_rag_context,
    embed_text,
    find_similar,
    generate_analysis,
    store_incident,
)


def process_incident(raw_incident: dict):
    incident = Incident.from_raw(raw_incident)
    embedding = embed_text(incident.text)

    similar = find_similar(
        embedding,
        service=incident.service,
    )

    context = build_rag_context(incident, similar)

    analysis = generate_analysis(context)

    store_incident(
        incident=incident,
        embedding=embedding,
        summary=analysis[:500],
    )

    return analysis



if __name__ == "__main__":
    incident = {
        "id": "inc-0001",
        "service": "payment",
        "severity": "HIGH",
        "title": "500 errors",
        "description": "Error raises when using payment service"
    }

    process_incident(incident)
