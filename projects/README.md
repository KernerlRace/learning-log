# Projects

Rules for every project: a README with an architecture diagram, a "what went wrong and what I fixed" section, and at
least one measured number. Each project lives in its own repository; this page links to it once it exists.

| # | Project | What it proves | Stack | Done when | Deadline | Status |
|---|---|---|---|---|---|---|
| 0 | REST API with CI | I write proper engineering code | FastAPI, Postgres, Docker, GitHub Actions | deployed publicly, tests green in CI | Gate 0, January 2027 | planned |
| 1 | RAG with evals | I can build LLM systems and measure their quality | Python, vector search, an LLM API, an eval set | golden set, metrics report, public demo | Gate 1, August 2027 | planned |
| 2 | ML platform on Kubernetes | I can take models to production | Kubernetes, Terraform, MLflow, Prometheus, Grafana | one `terraform apply` brings everything up; canary deploys and alerts work | Gate 2, February 2028 | planned |
| 3 | LLM inference benchmarks | I understand the cost and speed of inference | vLLM, quantization, load testing | a public report on latency, throughput and cost per request | Gate 3, August 2028 | planned |

## Project 0 milestones

- [ ] API with several endpoints running locally (week 4)
- [ ] Tests, docker compose, error handling, README (week 5)
- [ ] Public deploy with a working link (week 6)
- [ ] Mini-RAG on top of this API, with quality numbers (weeks 9–10)

## Already running

[AI For Me](https://github.com/KernerlRace/Ai-For-Me): a voice-controlled personal assistant. It has a wake-word model
and an intent classifier trained on my own data, evaluation on held-out sets, and an active-learning loop that
retrains the classifier from labelled commands.
