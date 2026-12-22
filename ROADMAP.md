# Roadmap

From December 2026 to the end of 2027: from Python basics to ML engineering interviews, 3 hours a day, 6 days a week.
I solve the exercises and write the new projects by hand, without AI assistance.

## Levels and gates

Each level ends with a gate: a short list of things I must be able to do before moving on. The dates show the pace, the
gate decides. The week-by-week version is in [course/plan.json](course/plan.json) and in the course app.

| Level | Dates | Hours | Focus | Project | Gate |
|---|---|---|---|---|---|
| 1 | 21 Dec – 31 Jan | 108 | Python basics | none | 20 problems; a dictionary-counting function from an empty file in 15 minutes |
| 2 | 1 Feb – 4 Apr | 162 | algorithm patterns, SQL, files, errors, tests | A: CLI with tests | 60 problems; an easy one in 20 minutes; green CI |
| 3 | 5 Apr – 30 May | 117 | statistics, metrics, classical ML | B: ML pipeline | 75 problems; logistic regression from scratch in an hour |
| 4 | 31 May – 18 Jul | 126 | FastAPI, Postgres, Docker | C: ML service | 90 problems; the service is public, p50 and p95 measured |
| 5 | 19 Jul – 19 Sep | 153 | PyTorch, backpropagation, attention | D: neural network from scratch | 105 problems; a training loop from memory |
| 6 | 20 Sep – 2 Jan | 252 | MLOps, ML system design, interviews | E: ML system with monitoring | 140 problems; 5 mock interviews; a medium problem in 40 minutes |

After 2027: Kubernetes, Terraform and GPU serving in depth. The tracks below cover both this year and later.

## Skill tracks

### Foundations

**Math for ML.** Goal: derive the gradient of a simple model by hand and explain what the optimizer does.
- [ ] Linear algebra: vectors, matrices, eigenvalues, SVD
- [ ] Probability and statistics: distributions, Bayes' theorem, maximum likelihood
- [ ] Optimization: gradient descent and its variants
- [ ] Derive the gradient of logistic regression by hand

Resources: 3Blue1Brown *Essence of Linear Algebra*, MIT 18.06 (Gilbert Strang), *Mathematics for Machine Learning*.

**Algorithms and data structures.** Goal: about 140 problems in 2027, from the NeetCode 150 list, with the complexity
of each explained. Notes: [Big-O](notes/algorithms/big-o.md), [Hash table](notes/algorithms/hash-table.md).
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

**RAG.** Goal: explain every file of [rag-evals-service](https://github.com/KernerlRace/rag-evals-service).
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
- [ ] Quantization and batching (see [llm-inference-bench](https://github.com/KernerlRace/llm-inference-bench))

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

**Terraform and IaC.** Goal: one `terraform apply` brings up a whole ML platform.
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

Five projects written from scratch in 2027, one per level from level 2, described in [projects/](projects/README.md).
