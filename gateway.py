"""Unified FastAPI Gateway routing all 6 Softsasi Enterprise AI Suite models."""

import os
from fastapi import FastAPI
from pydantic import BaseModel
from openai import OpenAI

OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434/v1")

SUITE_MODELS = {
    "search": {
        "model": "Softsasi/store-1-search",
        "system": "You are Softsasi Store AI Search. Output ONLY raw valid JSON.",
    },
    "verify": {
        "model": "Softsasi/neural-1-verify",
        "system": "You are Neural-1-Verify. Classify claims as SUPPORTS, REFUTES, or NOT ENOUGH INFO.",
    },
    "erp": {
        "model": "Softsasi/insight-1-erp",
        "system": "You are Insight-1-ERP-Analytics, a bilingual EN/BN ERP BI & Text-to-SQL assistant.",
    },
    "commerce": {
        "model": "Softsasi/commerce-1-order",
        "system": "You are Commerce-1-Order-AI, a trilingual EN/BN/Banglish ordering assistant.",
    },
    "kanban": {
        "model": "Softsasi/kanban-1-planner",
        "system": "You are Kanban-1-Planner. Output ONLY raw valid Export v1 JSON.",
    },
    "publisher": {
        "model": "Softsasi/store-1-publisher",
        "system": "You are Store-1-Publisher, an ASO/SEO copywriter and legal policy generator.",
    },
}

app = FastAPI(
    title="Softsasi Enterprise AI Suite Gateway",
    description="Unified OpenAI-compatible router for all 6 Softsasi open-weight models (0.8B to 24B).",
    version="1.0.0",
)


class SuiteRequest(BaseModel):
    prompt: str
    temperature: float = 0.1
    max_tokens: int = 512


@app.get("/health")
def health():
    return {"status": "ok", "models": list(SUITE_MODELS.keys())}


@app.post("/v1/{task}")
def route_task(task: str, req: SuiteRequest):
    if task not in SUITE_MODELS:
        return {"error": f"Unknown task '{task}'. Choose from {list(SUITE_MODELS.keys())}"}
    cfg = SUITE_MODELS[task]
    client = OpenAI(base_url=OLLAMA_BASE_URL, api_key="ollama")
    resp = client.chat.completions.create(
        model=cfg["model"],
        messages=[
            {"role": "system", "content": cfg["system"]},
            {"role": "user", "content": req.prompt},
        ],
        temperature=req.temperature,
        max_tokens=req.max_tokens,
    )
    return {"task": task, "model": cfg["model"], "output": resp.choices[0].message.content}
