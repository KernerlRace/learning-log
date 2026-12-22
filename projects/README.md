# Projects

Rules for every project: a README with an architecture diagram, a "what went wrong and what I fixed" section, and at
least one measured number. Each project lives in its own repository; this page links to it once it exists.

## Published

| Project | What it is |
|---|---|
| [AI For Me](https://github.com/KernerlRace/Ai-For-Me) | a voice-controlled assistant: a wake-word model and an intent classifier trained on my own data, held-out evaluation, active learning |
| [rag-evals-service](https://github.com/KernerlRace/rag-evals-service) | RAG measured with a golden set, retrieval and answers evaluated separately |
| [llm-inference-bench](https://github.com/KernerlRace/llm-inference-bench) | LLM inference measured under load: latency, throughput and what limits them |
| [causal-method-advisor](https://github.com/KernerlRace/causal-method-advisor) | takes a CSV and a question in plain language and recommends a causal inference method, or says the data cannot answer it |

## 2027: from scratch, by hand

I write these from an empty file without AI assistance, and compare them with my published projects only afterwards.

| # | Project | What it proves | Stack | Done when | Level | Status |
|---|---|---|---|---|---|---|
| A | CLI problem tracker | I write clean, tested Python | Python, JSON, pytest, GitHub Actions | 15+ tests, green CI, I use it every day | 2, by 4 April | planned |
| B | ML pipeline on Bank Marketing (UCI) | I understand ML, not just `.fit()` | pandas, NumPy, scikit-learn | models compared on a held-out set with confidence intervals; the `duration` leak explained | 3, by 30 May | planned |
| C | ML service | I can take a model to its users | FastAPI, Postgres, Docker, GitHub Actions | public link, integration tests, measured p50 and p95 | 4, by 18 July | planned |
| D | Neural network from scratch | I know what happens inside the model | PyTorch, ONNX | ablation, 3 seeds, an honest comparison with TF-IDF | 5, by 19 September | planned |
| E | ML system with monitoring | I can keep a model healthy in production | MLflow, Prometheus, Grafana, Docker Compose | a bad model was stopped by the gate; a drift alert fired | 6, by the end of 2027 | planned |
