# ─────────────────────────────────────────────
#  config.py  —  LLM Compare Configuration
#  Edit this file to set your API key and
#  customise the available model list.
# ─────────────────────────────────────────────

# ── NVIDIA NIM API ──────────────────────────
NVIDIA_API_KEY = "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"
NVIDIA_BASE_URL = "https://integrate.api.nvidia.com/v1"

# ── SERVER ───────────────────────────────────
HOST = "0.0.0.0"
PORT = 8000
DEBUG = True

# ── DEFAULTS ────────────────────────────────
DEFAULT_MAX_TOKENS = 1024
DEFAULT_TEMPERATURE = 0.7
DEFAULT_TOP_P = 0.95

# ── SUPPORTED MODELS ────────────────────────
#  Each entry: { id, name, provider, tier, context_window }
#  tier: "fast" | "balanced" | "powerful"
MODELS = [
    # ── Meta Llama ──────────────────────────
    {
        "id": "meta/llama-3.3-70b-instruct",
        "name": "Llama 3.3 70B Instruct",
        "provider": "Meta",
        "tier": "balanced",
        "context_window": 128000,
    },
    {
        "id": "meta/llama-3.1-405b-instruct",
        "name": "Llama 3.1 405B Instruct",
        "provider": "Meta",
        "tier": "powerful",
        "context_window": 128000,
    },
    {
        "id": "meta/llama-3.1-70b-instruct",
        "name": "Llama 3.1 70B Instruct",
        "provider": "Meta",
        "tier": "balanced",
        "context_window": 128000,
    },
    {
        "id": "meta/llama-3.1-8b-instruct",
        "name": "Llama 3.1 8B Instruct",
        "provider": "Meta",
        "tier": "fast",
        "context_window": 128000,
    },
    {
        "id": "meta/llama3-70b-instruct",
        "name": "Llama 3 70B Instruct",
        "provider": "Meta",
        "tier": "balanced",
        "context_window": 8192,
    },
    {
        "id": "meta/llama3-8b-instruct",
        "name": "Llama 3 8B Instruct",
        "provider": "Meta",
        "tier": "fast",
        "context_window": 8192,
    },
    # ── Mistral AI ──────────────────────────
    {
        "id": "mistralai/mixtral-8x22b-instruct-v0.1",
        "name": "Mixtral 8×22B Instruct",
        "provider": "Mistral AI",
        "tier": "powerful",
        "context_window": 65536,
    },
    {
        "id": "mistralai/mixtral-8x7b-instruct-v0.1",
        "name": "Mixtral 8×7B Instruct",
        "provider": "Mistral AI",
        "tier": "balanced",
        "context_window": 32768,
    },
    {
        "id": "mistralai/mistral-large-2-instruct",
        "name": "Mistral Large 2 Instruct",
        "provider": "Mistral AI",
        "tier": "powerful",
        "context_window": 131072,
    },
    {
        "id": "mistralai/mistral-7b-instruct-v0.3",
        "name": "Mistral 7B Instruct v0.3",
        "provider": "Mistral AI",
        "tier": "fast",
        "context_window": 32768,
    },
    # ── Microsoft Phi ────────────────────────
    {
        "id": "microsoft/phi-3-medium-128k-instruct",
        "name": "Phi-3 Medium 128K",
        "provider": "Microsoft",
        "tier": "balanced",
        "context_window": 128000,
    },
    {
        "id": "microsoft/phi-3-mini-128k-instruct",
        "name": "Phi-3 Mini 128K",
        "provider": "Microsoft",
        "tier": "fast",
        "context_window": 128000,
    },
    {
        "id": "microsoft/phi-3-small-8k-instruct",
        "name": "Phi-3 Small 8K",
        "provider": "Microsoft",
        "tier": "fast",
        "context_window": 8192,
    },
    # ── Google Gemma ─────────────────────────
    {
        "id": "google/gemma-2-27b-it",
        "name": "Gemma 2 27B IT",
        "provider": "Google",
        "tier": "balanced",
        "context_window": 8192,
    },
    {
        "id": "google/gemma-2-9b-it",
        "name": "Gemma 2 9B IT",
        "provider": "Google",
        "tier": "fast",
        "context_window": 8192,
    },
    {
        "id": "google/gemma-7b",
        "name": "Gemma 7B",
        "provider": "Google",
        "tier": "fast",
        "context_window": 8192,
    },
    {
        "id": "google/codegemma-7b",
        "name": "CodeGemma 7B",
        "provider": "Google",
        "tier": "fast",
        "context_window": 8192,
    },
    # ── NVIDIA Nemotron ──────────────────────
    {
        "id": "nvidia/nemotron-4-340b-instruct",
        "name": "Nemotron 4 340B Instruct",
        "provider": "NVIDIA",
        "tier": "powerful",
        "context_window": 4096,
    },
    {
        "id": "nvidia/nemotron-mini-4b-instruct",
        "name": "Nemotron Mini 4B Instruct",
        "provider": "NVIDIA",
        "tier": "fast",
        "context_window": 4096,
    },
    {
        "id": "nvidia/llama-3.1-nemotron-70b-instruct",
        "name": "Nemotron Llama 3.1 70B",
        "provider": "NVIDIA",
        "tier": "balanced",
        "context_window": 128000,
    },
    # ── 01.AI Yi ─────────────────────────────
    {
        "id": "01-ai/yi-large",
        "name": "Yi Large",
        "provider": "01.AI",
        "tier": "powerful",
        "context_window": 32768,
    },
    {
        "id": "01-ai/yi-coder-9b-chat",
        "name": "Yi Coder 9B Chat",
        "provider": "01.AI",
        "tier": "fast",
        "context_window": 8192,
    },
    # ── Cohere ───────────────────────────────
    {
        "id": "cohere/command-r-plus",
        "name": "Command R+",
        "provider": "Cohere",
        "tier": "powerful",
        "context_window": 128000,
    },
    {
        "id": "cohere/command-r",
        "name": "Command R",
        "provider": "Cohere",
        "tier": "balanced",
        "context_window": 128000,
    },
    # ── Deepseek ─────────────────────────────
    {
        "id": "deepseek-ai/deepseek-v4-flash",
        "name": "Deepseek Flash",
        "provider": "Deepseek",
        "tier": "fast",
        "context_window": 16384,
    },
    {
        "id": "deepseek-ai/deepseek-v4-pro",
        "name": "Deepseek Pro",
        "provider": "Deepseek",
        "tier": "powerful",
        "context_window": 16384,
    },
    # ── Qwen ─────────────────────────────────
    {
        "id": "qwen/qwen2-72b-instruct",
        "name": "Qwen2 72B Instruct",
        "provider": "Qwen",
        "tier": "powerful",
        "context_window": 131072,
    },
    {
        "id": "qwen/qwen2-7b-instruct",
        "name": "Qwen2 7B Instruct",
        "provider": "Qwen",
        "tier": "fast",
        "context_window": 131072,
    },
]

# ── SYSTEM PROMPT (optional default) ────────
DEFAULT_SYSTEM_PROMPT = (
    "You are a helpful, accurate, and concise AI assistant."
)
