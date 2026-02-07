from uuid import NAMESPACE_URL, uuid5

from qdrant_client import QdrantClient
from qdrant_client.models import (
    Distance,
    FieldCondition,
    Filter,
    MatchValue,
    PointStruct,
    VectorParams,
)

from ..config import COLLECTION, QDRANT_URL, VECTOR_SIZE

client = QdrantClient(url=QDRANT_URL)

def ensure_collection():
    try:
        client.get_collection(collection_name=COLLECTION)
    except Exception:
        client.create_collection(
            collection_name=COLLECTION,
            vectors_config=VectorParams(size=VECTOR_SIZE, distance=Distance.COSINE),
        )

ensure_collection()


def store_incident(incident, embedding, summary):
    # Qdrant point IDs must be int or UUID; derive a stable UUID from the incident ID.
    point_id = str(uuid5(NAMESPACE_URL, incident.id))
    return client.upsert(
        collection_name=COLLECTION,
        points=[
           PointStruct(
               id=point_id, vector=embedding, payload={
                   "text": incident.text,
                   "summary": summary,
                   "service": incident.service,
                   "severity": incident.severity,
                   "incident_id": incident.id,
               }
           )
        ]
    )


def find_similar(embedding, service, top_k=3):
    return client.query_points(
        collection_name=COLLECTION,
        query=embedding,
        query_filter=Filter(
            must=[
                FieldCondition(
                    key="service",
                    match=MatchValue(value=service)
                )
            ]
        ),
        limit=top_k
    ).points
