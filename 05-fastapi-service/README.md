# 05 — FastAPI Service

A simple text-analysis API built with **FastAPI**, **Pydantic**, and **Uvicorn**, packaged and run using Docker.

The service accepts text through HTTP requests and returns basic statistics, including character count, word count, sentence count, and average word length.

## What was implemented

- Created a FastAPI application with `GET` and `POST` endpoints.
- Added a health-check endpoint (`/health`).
- Implemented a text-analysis endpoint (`/analyze`).
- Used Pydantic models to validate incoming requests and structure responses.
- Explored FastAPI's automatically generated interactive API documentation.
- Created a Docker image to package and run the service.

## Project structure

```text
05-fastapi-service/
├── tests/
├── └── api-tests.txt/
├── .dockerignore
├── .python-version
├── app.py
├── Dockerfile
├── pyproject.toml
├── README.md
└── uv.lock
```

## Running locally

Install dependencies:

```bash
uv sync
```

Start the development server:

```bash
uv run uvicorn app:app --reload
```

The API is available at:

- `http://localhost:8000/health` — health check
- `http://localhost:8000/docs` — interactive API documentation

## Running with Docker

Build the image:

```bash
docker build -t fastapi-service .
```

Run the container:

```bash
docker run --rm -p 8000:8000 fastapi-service
```

Open `http://localhost:8000/docs` to interact with the API.

## API endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Checks whether the service is running. |
| POST | `/analyze` | Receives text and returns basic statistics. |

Example request:

```json
{
    "text": "Docker makes applications easier to package."
}
```

Example response structure:

```json
{
  "characters": 44,
  "words": 6,
  "sentences": 1,
  "average_word_length": 6.5
}
```

## Key concepts

**FastAPI:** Python framework for defining HTTP APIs and their endpoints.

**Uvicorn:** ASGI server that runs the FastAPI application and handles HTTP requests.

**Pydantic:** Library used to validate incoming data and define structured request and response models.

**HTTP methods:** `GET` retrieves information, while `POST` submits data for processing.

**Automatic API documentation:** FastAPI generates interactive documentation from application routes and Pydantic models.

**Docker:** Packages the application and its dependencies into an image, allowing the service to run consistently across environments.

## What this exercise demonstrates

The distinction between an API framework and an application server: FastAPI defines the API, while Uvicorn runs it. Docker packages the application and its runtime environment.

The exercise also introduces a practical pattern for exposing Python functionality through HTTP endpoints, which can later be used to serve NLP models and other computational workflows.