from contextlib import asynccontextmanager
from threading import Lock
from time import perf_counter

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field, field_validator
from huggingface_hub import hf_hub_download
from llama_cpp import Llama

from app.config import (
    BASE_DIR,
    HF_REPO_ID,
    GGUF_FILENAME,
    BASE_MODEL,
    QUANTIZATION,
    MODEL_DIR,
    N_CTX,
    N_THREADS,
    N_GPU_LAYERS,
    DEFAULT_MAX_TOKENS,
    DEFAULT_TEMPERATURE,
    DEFAULT_SEED,
    REPEAT_PENALTY,
    SYSTEM_PROMPT,
)

model = None
model_lock = Lock()


@asynccontextmanager
async def lifespan(app: FastAPI):
    global model

    MODEL_DIR.mkdir(parents=True, exist_ok=True)

    local_path = MODEL_DIR / GGUF_FILENAME

    if not local_path.is_file():
        print("Downloading model from Hugging Face")

        local_path = hf_hub_download(
            repo_id=HF_REPO_ID,
            filename=GGUF_FILENAME,
            local_dir=str(MODEL_DIR),
            token=False,
        )

    print("Loading model on CPU")

    model = Llama(
        model_path=str(local_path),
        n_ctx=N_CTX,
        n_threads=N_THREADS,
        n_gpu_layers=N_GPU_LAYERS,
        chat_format="llama-3",
        verbose=False,
    )

    print("Model loaded successfully")

    try:
        yield
    finally:
        if model is not None:
            model.close()
            model = None


app = FastAPI(
    title="Talk Like Elon API",
    description="Fine-tuned Llama 3.2 3B Q4_K_M",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):

    question: str = Field(
        min_length=1,
        max_length=2000,
        strict=True,
    )

    max_new_tokens: int = Field(
        default=DEFAULT_MAX_TOKENS,
        ge=1,
        le=512,
        strict=True,
    )

    temperature: float = Field(
        default=DEFAULT_TEMPERATURE,
        ge=0,
        le=1.5,
        strict=True,
    )

    seed: int = Field(
        default=DEFAULT_SEED,
        strict=True,
    )

    @field_validator("question")
    @classmethod
    def validate_question(cls, value):
        value = value.strip()

        if not value:
            raise ValueError("Question cannot be empty")

        return value


class ChatResponse(BaseModel):
    answer: str
    latency_ms: float


@app.get("/")
def root():
    return {
        "message": "Talk Like Elon API",
        "docs": "/docs",
        "interface": "/ui/",
    }


@app.get("/health")
def health():

    if model is None:
        raise HTTPException(
            status_code=503,
            detail="Model not ready",
        )

    return {
        "status": "ok",
        "model": HF_REPO_ID,
        "base_model": BASE_MODEL,
        "quantization": QUANTIZATION,
    }


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    if model is None:
        raise HTTPException(
            status_code=503,
            detail="Model not loaded",
        )

    try:
        with model_lock:

            start = perf_counter()

            output = model.create_chat_completion(
                messages=[
                    {
                        "role": "system",
                        "content": SYSTEM_PROMPT,
                    },
                    {
                        "role": "user",
                        "content": request.question,
                    },
                ],
                max_tokens=request.max_new_tokens,
                temperature=request.temperature,
                seed=request.seed % (2**32 - 1),
                repeat_penalty=REPEAT_PENALTY,
            )

            latency_ms = (
                perf_counter() - start
            ) * 1000

        answer = output["choices"][0]["message"]["content"]

        return ChatResponse(
            answer=(answer or "").strip(),
            latency_ms=round(latency_ms, 2),
        )

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error),
        ) from error

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail="Model inference failed",
        ) from error


app.mount(
    "/ui",
    StaticFiles(
        directory=str(BASE_DIR / "ui"),
        html=True,
    ),
    name="ui",
)
