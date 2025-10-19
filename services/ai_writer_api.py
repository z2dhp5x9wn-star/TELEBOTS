"""FastAPI service that proxies requests to the DeepSeek API."""

from __future__ import annotations

import os
from typing import Any, Dict

import requests
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Luci AI Writer", version="1.0.0")
API_KEY = os.getenv("DEEPSEEK_API_KEY")
API_URL = os.getenv("DEEPSEEK_API_URL")
if not API_URL:
    raise RuntimeError("DEEPSEEK_API_URL environment variable is required")


class GenerateRequest(BaseModel):
    title: str
    prompt: str


def _call_deepseek(payload: Dict[str, Any]) -> Dict[str, Any]:
    headers = {"Authorization": f"Bearer {API_KEY}"} if API_KEY else {}
    try:
        response = requests.post(API_URL, json=payload, headers=headers, timeout=20)
        response.raise_for_status()
    except requests.RequestException as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
    data = response.json()
    return data


@app.post("/generate")
async def generate(request: GenerateRequest) -> Dict[str, str]:
    payload = {
        "model": "deepseek-chat",
        "messages": [
            {"role": "system", "content": "You craft short marketing CTAs."},
            {"role": "user", "content": request.prompt},
        ],
    }
    data = _call_deepseek(payload)
    try:
        text = data["choices"][0]["message"]["content"].strip()
    except (KeyError, IndexError, AttributeError):
        raise HTTPException(status_code=502, detail="Unexpected DeepSeek response format")
    return {"cta": text}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("services.ai_writer_api:app", host="0.0.0.0", port=8000)
