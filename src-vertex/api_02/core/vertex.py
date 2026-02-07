from vertexai import init
from vertexai.generative_models import GenerativeModel
from vertexai.language_models import TextEmbeddingModel

from ..config import EMBEDDING_MODEL, LLM_MODEL, LOCATION, PROJECT_ID

init(
    project=PROJECT_ID,
    location=LOCATION
)

model_embedding = TextEmbeddingModel.from_pretrained(EMBEDDING_MODEL)
model_llm = GenerativeModel(LLM_MODEL)


def embed_text(text: str) -> list[float]:
    return model_embedding.get_embeddings([text])[0].values


def generate_analysis(context: str) -> str:
    """
    context == incident enriched with RAG context
    """
    prompt = f"""
    {context}

    You are a SWE.
    Summarize the customer's ticket into a short technical summary with:
    - suspected cause
    - affected component
    - suggested next step
    """
    response = model_llm.generate_content(prompt)
    return response.text
