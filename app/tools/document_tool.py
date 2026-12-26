"""Local document search tool for loyalty and win-back information."""

import json
from pathlib import Path

from langchain_core.tools import tool

DATA_FILE = Path(__file__).resolve().parents[2] / "data" / "documents.json"


def _load_documents() -> list[dict]:
    if not DATA_FILE.exists():
        return []

    with DATA_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)


@tool
def search_documents(query: str) -> str:
    """Search loyalty, campaign, and payment documents by keyword."""

    documents = _load_documents()
    search_term = query.lower().strip()

    if not search_term:
        return json.dumps([])

    results = [
        document for document in documents
        if search_term in document.get("title", "").lower()
        or search_term in document.get("category", "").lower()
        or search_term in document.get("content", "").lower()
    ]

    return json.dumps(results, ensure_ascii=False)