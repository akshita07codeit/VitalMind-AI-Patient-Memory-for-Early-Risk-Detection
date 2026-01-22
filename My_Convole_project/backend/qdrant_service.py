import os
from dotenv import load_dotenv
from qdrant_client import QdrantClient
from qdrant_client.models import Filter, FieldCondition, MatchValue
from sentence_transformers import SentenceTransformer

# ------------------------------------------------------------
# Load environment variables
# ------------------------------------------------------------
load_dotenv()

QDRANT_URL = os.getenv("QDRANT_URL")
QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")

COLLECTION_NAME = "patient_risk_memory"

if not QDRANT_URL or not QDRANT_API_KEY:
    raise ValueError("QDRANT_URL or QDRANT_API_KEY not found in .env file")

# ------------------------------------------------------------
# Initialize Qdrant client & embedding model
# ------------------------------------------------------------
client = QdrantClient(
    url=QDRANT_URL,
    api_key=QDRANT_API_KEY
)

model = SentenceTransformer("all-MiniLM-L6-v2")

# ------------------------------------------------------------
# Search patient memory
# ------------------------------------------------------------
def search_patient_memory(patient_id: str, query: str, limit: int = 5):
    query_vector = model.encode(query).tolist()

    results = client.query_points(
        collection_name=COLLECTION_NAME,
        query=query_vector,
        limit=limit,
        with_payload=True,
        query_filter=Filter(
            must=[
                FieldCondition(
                    key="patient_id",
                    match=MatchValue(value=patient_id)
                )
            ]
        )
    )

    evidence = []
    total_risk = 0.0

    for point in results.points:
        payload = point.payload

        risk = payload.get("risk_score", 0)
        total_risk += risk

        evidence.append({
            "event_type": payload.get("event_type"),
            "date": payload.get("date"),
            "text": payload.get("text"),
            "severity": payload.get("severity"),
            "risk_score": risk
        })

    return evidence, round(total_risk, 2)

# ------------------------------------------------------------
# Generate clinical recommendation
# ------------------------------------------------------------
def generate_recommendation(total_risk: float) -> str:
    if total_risk >= 2.5:
        return "🔴 HIGH RISK: Immediate clinical intervention required."
    elif total_risk >= 1.5:
        return "🟡 MODERATE RISK: Schedule follow-up and lifestyle monitoring."
    else:
        return "🟢 LOW RISK: Continue routine monitoring."
