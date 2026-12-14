import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

HF_REPO_ID = "moamen100/Llama-3.2-3B-Talk-Like-Elon-GGUF"
GGUF_FILENAME = "elon-llama-3b.Q4_K_M.gguf"
BASE_MODEL = "unsloth/Llama-3.2-3B-Instruct"
QUANTIZATION = "Q4_K_M"

MODEL_DIR = BASE_DIR / "models"

N_CTX = 2048
N_THREADS = min(2, os.cpu_count() or 1)
N_GPU_LAYERS = 0

DEFAULT_MAX_TOKENS = 256
DEFAULT_TEMPERATURE = 0.7
DEFAULT_SEED = 42
REPEAT_PENALTY = 1.15

SYSTEM_PROMPT = (
    "Respond in a style inspired by Elon Musk. "
    "You are an AI simulation, not the real Elon Musk."
)
