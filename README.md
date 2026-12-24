# Containerized Log-Triage AI Agent

A lightweight Python AI agent that inspects application crash logs using **Gemini tool calling**, identifies the root cause, and outputs a structured 3-bullet remediation plan—packaged with production-minded **Docker** and **Docker Compose** best practices.

## Architecture

- **`agent` (`python:3.12-slim`)**: Runs a minimal SRE triage agent powered by the Google GenAI SDK (`google-genai`). It calls a local tool function (`read_recent_logs`) to inspect mounted crash logs before generating a diagnosis.
- **`redis` (`redis:7-alpine`)**: Pre-wired companion service on a custom bridge network with a `redis-cli ping` healthcheck and a named volume (`redis_data`) for persisting state as the project expands.
- **Read-Only Bind Mount**: Local `./logs` is mounted into the agent container at `/data/logs:ro`, allowing log inspection without write access to host files.

## Project Structure

```text
log-triage-agent/
├── Dockerfile
├── compose.yaml
├── requirements.txt
├── agent.py
├── .dockerignore
├── .gitignore
└── logs/
    └── app.log
