# Talk Like Elon

**Built with Llama**

An end-to-end university project for fine-tuning,
quantizing, evaluating, and deploying a small language
model inspired by Elon Musk's conversational style.

This application is an educational AI simulation.
It is not Elon Musk and is not affiliated with him.

## Project Pipeline

1. Dataset collection and preprocessing.
2. QLoRA fine-tuning using Unsloth.
3. Base vs fine-tuned model evaluation.
4. GGUF conversion and Q4_K_M quantization.
5. Post-quantization quality and performance evaluation.
6. CPU deployment using FastAPI.
7. Web-based chat interface.

## Model Details

| Property | Value |
|---|---|
| Base Model | Llama 3.2 3B Instruct |
| Fine-tuning | Unsloth + QLoRA |
| Parameters | 3 Billion |
| Quantization | Q4_K_M |
| Model Format | GGUF |
| Inference Engine | llama.cpp |
| Deployment Device | CPU |
| Training GPU | NVIDIA Tesla T4 |

## Hugging Face Model

Download the quantized model from:

https://huggingface.co/moamen100/Llama-3.2-3B-Talk-Like-Elon-GGUF

The model is downloaded automatically by the backend.

## Dataset

The dataset contains question-answer pairs collected
and processed from publicly available Elon Musk interviews.

| Split | Samples |
|---|---:|
| Total | 371 |
| Training | 297 |
| Held-out Evaluation | 74 |

## Fine-Tuning Configuration

| Parameter | Value |
|---|---|
| LoRA Rank | 16 |
| LoRA Alpha | 16 |
| Learning Rate | 2e-4 |
| Epochs | 3 |
| Training Steps | 114 |
| Final Training Loss | 2.3572 |
| Training Time | 236.9 seconds |

## Evaluation Results

| Model | ROUGE-L | BERTScore F1 |
|---|---:|---:|
| Base Model | 0.11996 | 0.82430 |
| Fine-tuned Model | 0.12269 | 0.83274 |
| F16 GGUF | 0.12271 | 0.83238 |
| Q4_K_M GGUF | 0.12621 | 0.83642 |

All models were evaluated using 74 held-out questions.

Cross-stage comparisons should be interpreted cautiously
because the inference environments were different.

## Quantization Performance

| Metric | F16 | Q4_K_M |
|---|---:|---:|
| Model Size | 5.99 GiB | 1.88 GiB |
| Average Latency | 120.01 s | 45.69 s |
| Effective Tokens/sec | 1.16 | 2.58 |

Quantization achieved:

- 68.61% model size reduction.
- 61.93% average latency reduction.
- Approximately 2.21x generation throughput.
- Comparable automated evaluation scores.

Both GGUF models were evaluated on the same CPU
runtime using identical generation settings.

No statistically significant quality difference was
detected in ROUGE-L or BERTScore between the two
GGUF models.

## Repository Structure

```text
Talk-Like-Elon/
├── .devcontainer/
│   └── devcontainer.json
├── app/
│   ├── main.py
│   └── config.py
├── data/
│   └── elon_qa.json
├── notebooks/
│   ├── post_quantization_evaluation.ipynb
│   └── restore_f16.ipynb
├── results/
├── ui/
├── notebook.ipynb
├── requirements.txt
├── report.pdf
└── README.md
```

## Installation

Python 3.11 is recommended.

```bash
git clone https://github.com/Moamenwael1/Talk-Like-Elon.git
cd Talk-Like-Elon

python -m venv .venv
source .venv/bin/activate

python -m pip install --prefer-binary -r requirements.txt
```

## Run the Application

```bash
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000
```

The model is loaded during application startup.

## GitHub Codespaces

1. Open the repository on GitHub.
2. Select Code > Codespaces.
3. Create a Codespace.
4. The devcontainer is configured to install dependencies.
5. Start the FastAPI server.
6. Open the Ports panel.
7. Set port 8000 visibility to Public for the demonstration.
8. Open the forwarded address and navigate to /ui/.

The public endpoint is available while the Codespace
and application are running.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /health | Model status and configuration |
| POST | /chat | Generate a response |
| GET | /docs | Swagger API documentation |
| GET | /ui/ | Web chat interface |

### Health Check

```bash
curl http://localhost:8000/health
```

Example response:

```json
{
  "status": "ok",
  "model": "moamen100/Llama-3.2-3B-Talk-Like-Elon-GGUF",
  "base_model": "unsloth/Llama-3.2-3B-Instruct",
  "quantization": "Q4_K_M"
}
```

### Chat Request

```bash
curl -X POST http://localhost:8000/chat \
-H "Content-Type: application/json" \
-d '{
  "question": "Why is colonizing Mars important?",
  "temperature": 0.7,
  "max_tokens": 128,
  "seed": 42
}'
```

The response contains:

- answer: Generated response.
- latency_ms: Response latency in milliseconds.

## Request Parameters

| Parameter | Description | Default |
|---|---|---|
| question | User question | Required |
| temperature | Generation randomness | 0.7 |
| max_tokens | Maximum generated tokens | 256 |
| seed | Optional generation seed | Optional |

Requests are validated using Pydantic.

## Web Interface

The web interface supports:

- Independent question answering.
- Temperature configuration.
- Maximum token configuration.
- Optional seed configuration.
- Model health indicator.
- Response latency display.
- API error handling.
- AI simulation disclaimer.

## Evaluation Artifacts

The results directory contains training logs,
evaluation summaries, generated responses,
quantization comparisons, and performance charts.

Additional qualitative evaluation was performed
using an AI judge. It was not independently
validated by human reviewers.

## Limitations

- Small training dataset.
- Potential hallucinations and unsupported claims.
- Repetitive responses.
- Limited reference grounding.
- Possible overfitting.
- CPU inference latency varies by hardware.
- The restored F16 export was not verified to be
  bit-identical to the original export.

## Ethics

This model is intended for educational purposes only.

Generated responses must not be represented as
authentic Elon Musk quotations or used for
deceptive impersonation.

## License

The model is distributed under the Llama 3.2
Community License and Acceptable Use Policy.

The model license and attribution notice are
available in the Hugging Face repository.

## Acknowledgments

- Meta AI
- Unsloth
- Hugging Face
- llama.cpp
- FastAPI
- GitHub Codespaces

Developed as part of a university LLM
fine-tuning and deployment project.
