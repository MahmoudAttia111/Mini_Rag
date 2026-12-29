# Mini-RAG

RAG application (FastAPI + PostgreSQL/pgvector) deployed with Docker Compose behind Nginx, with Prometheus and Grafana monitoring.

## Stack
FastAPI · PostgreSQL + pgvector · Qdrant · SQLAlchemy (async) + Alembic · Groq (LLM) · Cohere (embeddings) · Docker Compose · Nginx · Prometheus · Grafana

## Architecture
Client → Nginx → FastAPI → PostgreSQL (pgvector) / Qdrant
Monitoring: Prometheus + node-exporter + postgres-exporter → Grafana

## Run with Docker
```bash
cd docker
# copy the example env files and fill in your own values
cp minirag/alembic.example.ini minirag/alembic.ini
docker compose up -d --build
```
API docs: `http://localhost/docs` (through Nginx).

## Roadmap
- Celery + RabbitMQ/Redis for background processing (in progress)
- CI/CD with GitHub Actions, domain and HTTPS