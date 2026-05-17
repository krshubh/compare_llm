"""
app.py  —  LLM Compare Backend
FastAPI server that proxies requests to NVIDIA NIM API.

Run:
    pip install fastapi uvicorn httpx
    python app.py
"""

import asyncio
import time
from typing import List, Optional

import httpx
import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

import api.config as config

# ─────────────────────────────────────────────
app = FastAPI(title="LLM Compare", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve the UI (index.html) at root
app.mount("/static", StaticFiles(directory="."), name="static")


# ─── SCHEMAS ──────────────────────────────────

class Message(BaseModel):
    role: str          # "user" | "assistant" | "system"
    content: str


class SingleChatRequest(BaseModel):
    model: str
    messages: List[Message]
    max_tokens: int = config.DEFAULT_MAX_TOKENS
    temperature: float = config.DEFAULT_TEMPERATURE
    top_p: float = config.DEFAULT_TOP_P
    system_prompt: Optional[str] = config.DEFAULT_SYSTEM_PROMPT
    api_key: Optional[str] = None   # override config key from UI


class CompareChatRequest(BaseModel):
    model_a: str
    model_b: Optional[str] = None   # None = single-model mode
    messages: List[Message]
    max_tokens: int = config.DEFAULT_MAX_TOKENS
    temperature: float = config.DEFAULT_TEMPERATURE
    top_p: float = config.DEFAULT_TOP_P
    system_prompt: Optional[str] = config.DEFAULT_SYSTEM_PROMPT
    api_key: Optional[str] = None


class ModelInfo(BaseModel):
    id: str
    name: str
    provider: str
    tier: str
    context_window: int


# ─── HELPERS ──────────────────────────────────

def build_messages(messages: List[Message], system_prompt: Optional[str]) -> list:
    """Prepend system prompt if provided."""
    built = []
    if system_prompt:
        built.append({"role": "system", "content": system_prompt})
    built.extend([{"role": m.role, "content": m.content} for m in messages])
    return built


async def call_nvidia(
    model: str,
    messages: list,
    max_tokens: int,
    temperature: float,
    top_p: float,
    api_key: str,
) -> dict:
    """
    Call NVIDIA NIM /chat/completions and return a result dict with
    { text, model, latency_ms, prompt_tokens, completion_tokens, error }.
    """
    start = time.monotonic()
    result = {
        "model": model,
        "text": "",
        "latency_ms": 0,
        "prompt_tokens": 0,
        "completion_tokens": 0,
        "error": None,
    }

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }
    payload = {
        "model": model,
        "messages": messages,
        "max_tokens": max_tokens,
        "temperature": temperature,
        "top_p": top_p,
        "stream": False,
    }

    try:
        async with httpx.AsyncClient(timeout=120.0) as client:
            response = await client.post(
                f"{config.NVIDIA_BASE_URL}/chat/completions",
                headers=headers,
                json=payload,
            )
            result["latency_ms"] = int((time.monotonic() - start) * 1000)

            if response.status_code != 200:
                err = response.json() if response.content else {}
                result["error"] = err.get("detail") or err.get("message") or f"HTTP {response.status_code}"
                return result

            data = response.json()
            choice = data.get("choices", [{}])[0]
            result["text"] = choice.get("message", {}).get("content", "")
            usage = data.get("usage", {})
            result["prompt_tokens"] = usage.get("prompt_tokens", 0)
            result["completion_tokens"] = usage.get("completion_tokens", 0)

    except httpx.TimeoutException:
        result["latency_ms"] = int((time.monotonic() - start) * 1000)
        result["error"] = "Request timed out (120s)"
    except Exception as exc:
        result["latency_ms"] = int((time.monotonic() - start) * 1000)
        result["error"] = str(exc)

    return result


# ─── ROUTES ───────────────────────────────────

@app.get("/")
async def serve_ui():
    return FileResponse("index.html")


@app.get("/api/models", response_model=List[ModelInfo])
async def get_models():
    """Return all configured models."""
    return config.MODELS


@app.get("/api/config")
async def get_public_config():
    """Return non-secret config values for the UI."""
    return {
        "default_max_tokens": config.DEFAULT_MAX_TOKENS,
        "default_temperature": config.DEFAULT_TEMPERATURE,
        "default_top_p": config.DEFAULT_TOP_P,
        "default_system_prompt": config.DEFAULT_SYSTEM_PROMPT,
        "api_key_configured": bool(
            config.NVIDIA_API_KEY and not config.NVIDIA_API_KEY.startswith("nvapi-REPLACE")
        ),
    }


@app.post("/api/chat/single")
async def single_chat(req: SingleChatRequest):
    """Run a single-model chat completion."""
    key = req.api_key or config.NVIDIA_API_KEY
    if not key or key.startswith("nvapi-REPLACE"):
        raise HTTPException(status_code=401, detail="No valid NVIDIA API key configured.")

    msgs = build_messages(req.messages, req.system_prompt)
    result = await call_nvidia(
        model=req.model,
        messages=msgs,
        max_tokens=req.max_tokens,
        temperature=req.temperature,
        top_p=req.top_p,
        api_key=key,
    )
    return result


@app.post("/api/chat/compare")
async def compare_chat(req: CompareChatRequest):
    """
    Run two model completions in parallel for the same query.
    If model_b is None, only model_a is called (single mode).
    """
    key = req.api_key or config.NVIDIA_API_KEY
    if not key or key.startswith("nvapi-REPLACE"):
        raise HTTPException(status_code=401, detail="No valid NVIDIA API key configured.")

    msgs = build_messages(req.messages, req.system_prompt)

    if req.model_b:
        result_a, result_b = await asyncio.gather(
            call_nvidia(req.model_a, msgs, req.max_tokens, req.temperature, req.top_p, key),
            call_nvidia(req.model_b, msgs, req.max_tokens, req.temperature, req.top_p, key),
        )
        return {"mode": "compare", "result_a": result_a, "result_b": result_b}
    else:
        result_a = await call_nvidia(
            req.model_a, msgs, req.max_tokens, req.temperature, req.top_p, key
        )
        return {"mode": "single", "result_a": result_a, "result_b": None}


# ─── ENTRY ────────────────────────────────────

if __name__ == "__main__":
    print(f"\n🚀  LLM Compare running → http://{config.HOST}:{config.PORT}\n")
    uvicorn.run("app:app", host=config.HOST, port=config.PORT, reload=config.DEBUG)
