# Roadmap

From November 2026: AI/LLM engineering first, then MLOps and ML platform engineering. Foundations take 20–25% of the
time throughout, because they do not go out of date when the tools change.

## Phases and gates

Each phase ends with a gate: a short list of things that must be done and public before moving on.

| Phase | Gate | Must be done |
|---|---|---|
| 0 | **Gate 0**, January 2027 | Project 0 deployed with tests and CI; mini-RAG with a quality metric; one-page CV; at least 50 algorithm problems |
| 1 | **Gate 1**, August 2027 | Project 1: RAG with a golden set, a metrics report and a public demo |
| 2 | **Gate 2**, February 2028 | Project 2: an ML platform on Kubernetes, brought up by one `terraform apply` |
| 3 | **Gate 3**, August 2028 | Project 3: a public LLM inference benchmark report |

Every six months I check three things: which parts of my stack AI tools already do, what I am responsible for, and
what fresh job postings ask for. Once a quarter I build one small project on a new technology and write a short note
on it.

## Phase 0, week by week (November 2026 – February 2027)

Every week also has about 5 algorithm problems and 2–3 concept notes.

| Week | Start | Focus | Result of the week |
|---|---|---|---|
| 1 | 9 Nov | Git/GitHub, Linux, Python environment, editor; start algorithms and linear algebra | repository on GitHub, first problems |
| 2 | 16 Nov | Python like an engineer: type hints, pytest, packaging; a small CLI tool with tests | CLI with tests |
| 3 | 23 Nov | Docker and GitHub Actions | CI runs the tests, app in a container |
| 4 | 30 Nov | Project 0: an API with several endpoints | API running locally |
| 5 | 7 Dec | Project 0: tests, docker compose, error handling | green CI, README |
| 6 | 14 Dec | Project 0: public deploy | working link to the service |
| 7 | 21 Dec | Buffer for exams and holidays: algorithms and probability only | 5 problems and notes |
| 8 | 28 Dec | ML basics: scikit-learn, validation, metrics; CV draft | notebook with a clean ML pipeline, CV v1 |
| 9 | 4 Jan | Embeddings and vector search; mini-RAG over my own documents | working prototype |
| 10 | 11 Jan | RAG evaluation: 20 questions and a metric, served through the Project 0 API | mini-RAG deployed with quality numbers |
| 11 | 18 Jan | One-page CV, LinkedIn, pinned repositories, placement vacancy list | **Gate 0** |
| 12 | 25 Jan | Mock interviews out loud, first placement applications | at least 5 applications sent |

## Skill tracks

### Foundations

**Math for ML.** Goal: derive the gradient of a simple model by hand and explain what the optimizer does.
- [ ] Linear algebra: vectors, matrices, eigenvalues, SVD
- [ ] Probability and statistics: distributions, Bayes' theorem, maximum likelihood
- [ ] Optimization: gradient descent and its variants
- [ ] Derive the gradient of logistic regression by hand

Resources: 3Blue1Brown *Essence of Linear Algebra*, MIT 18.06 (Gilbert Strang), *Mathematics for Machine Learning*.

**Algorithms and data structures.** Goal: about 150 problems at NeetCode 150 level, with the complexity of each
explained; at least 50 by Gate 0. Notes: [Big-O](notes/algorithms/big-o.md), [Hash table](notes/algorithms/hash-table.md).
- [ ] Arrays, hash tables, two pointers, sliding window
- [ ] Stack, queue, linked lists
- [ ] Trees, graphs, BFS and DFS
- [ ] Dynamic programming basics
- [ ] Time and space complexity for every solved problem

Resources: NeetCode roadmap and the 150 list, LeetCode.

**Python engineering.** Goal: typed, tested code that is ready for code review. Notes: [Python reference](notes/python/README.md).
- [ ] Type hints (mypy or pyright)
- [ ] pytest: fixtures, parametrization, mocks
- [ ] Packages and environments (venv, uv, `pyproject.toml`)
- [ ] async/await
- [ ] Profiling

Resources: *Fluent Python*, pytest documentation.

**Linux, Git, networking.** Goal: work in the shell, explain DNS/HTTP/TLS, open a pull request to someone else's repository.
- [ ] Shell: pipes, permissions, processes, ssh
- [ ] Git: branches, rebase, pull requests
- [ ] DNS, HTTP, TLS at the "I can explain it" level
- [ ] A pull request to someone else's repository

Resources: MIT *The Missing Semester*.

**SQL and databases.** Goal: Postgres indexes, transactions and query plans; vector search with pgvector.
- [ ] JOINs, grouping, window functions
- [ ] Indexes and `EXPLAIN ANALYZE`
- [ ] Transactions and isolation levels
- [ ] pgvector: storing and searching embeddings

Resources: Postgres documentation.

**System design.** Goal: draw and defend the design of a service with queues, caching, retries and monitoring.
- [ ] Queues and asynchronous processing
- [ ] Caching
- [ ] Retries, idempotency, timeouts
- [ ] Scaling and bottlenecks
- [ ] Work through "a RAG platform for a million documents"

Resources: *Designing Data-Intensive Applications* (Martin Kleppmann).

### ML and deep learning

**Classical ML.** Goal: a clean ML pipeline with correct validation and metrics; one finished Kaggle competition.
- [ ] Train/validation/test splits and cross-validation
- [ ] Data leakage
- [ ] Metrics: precision, recall, ROC-AUC, F1
- [ ] Trees and gradient boosting
- [ ] One finished Kaggle competition

Resources: scikit-learn user guide, Kaggle Learn.

**Deep learning with PyTorch.** Goal: write an MLP, a CNN and a small transformer from scratch and explain backpropagation.
- [ ] Tensors and autograd
- [ ] MLP from scratch
- [ ] CNN
- [ ] Training loop, regularization, debugging training
- [ ] A small transformer from scratch

Resources: Andrej Karpathy *Neural Networks: Zero to Hero*, PyTorch documentation.

**Transformers.** Goal: explain self-attention and what happens during LLM training and inference.
- [ ] Self-attention and positional encoding
- [ ] Tokenization
- [ ] How training and inference differ
- [ ] Key lectures of Stanford CS224N

Resources: Stanford CS224N, Hugging Face course.

### LLM engineering

**Embeddings and vector search.** Goal: build vector search and explain how to measure its quality.
- [ ] What an embedding is and how to choose the model
- [ ] Cosine similarity and indexes (HNSW)
- [ ] pgvector
- [ ] Hybrid search: vector plus keyword

**RAG.** Goal: a mini-RAG over my own documents evaluated on 20 questions (Gate 0), then Project 1.
- [ ] Chunking and its effect on quality
- [ ] Reranking
- [ ] Structured output
- [ ] Mini-RAG over my own documents
- [ ] Evaluation: a 20-question set and a metric

**LLM evals.** Goal: a golden set, automatic evaluation, and knowing where LLM-as-judge goes wrong.
- [ ] How to build a golden set
- [ ] RAG metrics: retrieval and answer measured separately
- [ ] LLM-as-judge and its biases
- [ ] Evals run automatically in CI

**Agents and tool use.** Goal: an agent with tools that can be measured and debugged.
- [ ] Tool use / function calling
- [ ] The agent loop and how it fails
- [ ] Step and cost limits
- [ ] Tracing calls

**Fine-tuning with LoRA.** Goal: fine-tune a small model with LoRA/QLoRA and compare it with the base model on a metric.
- [ ] When fine-tuning is needed and when RAG is enough
- [ ] LoRA and QLoRA
- [ ] Data preparation
- [ ] Comparison with the base model on a metric

**Cost and latency.** Goal: compute the cost and latency of a request and know how to reduce them.
- [ ] Tokens and the cost of a request
- [ ] Prompt and result caching
- [ ] Time to first token and throughput
- [ ] Quantization and batching (linked to Project 3)

Resources: *AI Engineering* (Chip Huyen), Hugging Face course, PEFT, pgvector and vLLM documentation.

### MLOps

**Docker.** Goal: small, reproducible images and services run with compose.
- [ ] Dockerfile, layers, multi-stage builds
- [ ] docker compose
- [ ] Networks and volumes
- [ ] Image security: non-root user, scanning

**Kubernetes (CKA level).** Goal: deploy, debug and update an application in a cluster.
- [ ] Pods, Deployments, Services, Ingress
- [ ] ConfigMap and Secret
- [ ] Probes, resources, HPA
- [ ] Helm
- [ ] Debugging: logs, describe, events
- [ ] Practice on killer.sh if I take the CKA

**Terraform and IaC.** Goal: one `terraform apply` brings up all of Project 2's infrastructure.
- [ ] Providers, resources, variables
- [ ] State and remote state storage
- [ ] Modules
- [ ] Plan/apply in CI

**CI/CD for ML.** Goal: a pipeline that tests, trains, registers and rolls out a model on its own.
- [ ] GitHub Actions
- [ ] DVC or MLflow
- [ ] Model registry
- [ ] Orchestration (Airflow or Prefect)
- [ ] Canary deployment

**Model serving and GPUs.** Goal: deploy a model and measure latency, throughput and cost per request.
- [ ] Serving with FastAPI
- [ ] KServe or vLLM
- [ ] Batching and quantization
- [ ] Load testing

**Observability.** Goal: metrics, alerts and tracing for an ML system, including data drift.
- [ ] Prometheus and Grafana
- [ ] Alerts
- [ ] Data drift
- [ ] Tracing LLM calls (OpenTelemetry, Langfuse)

**AWS.** Goal: one cloud in depth: compute, storage, networking, IAM, ML services.
- [ ] Free Plan account with a budget alert
- [ ] IAM: roles and least privilege
- [ ] EC2/ECS/EKS, S3, VPC
- [ ] SageMaker at the level of understanding
- [ ] Optional: AWS ML Engineer Associate certificate

Resources: DataTalks.Club MLOps Zoomcamp, *Designing Machine Learning Systems* (Chip Huyen), the documentation of
each tool.

## Projects

Four portfolio projects, one per phase, described in [projects/](projects/README.md).
