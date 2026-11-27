# 01 — Hello Docker

A minimal Python application used to introduce the fundamentals of Docker.

The application prints a greeting, the Python version and the operating system on which it is running.

The purpose is to understand how to build a Docker image and execute an application inside a container.

## Requirements

- Python 3.12+
- [UV](https://docs.astral.sh/uv/)
- [Docker Desktop](https://www.docker.com/products/docker-desktop/)

## 1. Initialise the Python project

The project was initialised using UV:

```powershell
uv python pin 3.12
uv init --bare
uv venv
```

Run the application locally:

```powershell
uv run python app.py
```

## 2. Build the Docker image

From this directory, execute:

```powershell
docker build -t hello-docker .
```

This builds an image using `python:3.12-slim` as its base image.

## 3. Run the container

```powershell
docker run hello-docker
```

Expected output:

```text
Hello from Docker!
Python version: 3.12.x
Operating system: Linux
```

The application runs inside a Linux-based container, independently of the Windows host environment.

## 4. Inspect images and containers

List available images:

```powershell
docker images
```

List running containers:

```powershell
docker ps
```

List all containers, including stopped ones:

```powershell
docker ps -a
```

## 5. Rebuild after modifying the application

Docker images are built from the current project files. Changes to `app.py` are not automatically reflected in an existing image.

After modifying the application, rebuild it:

```powershell
docker build -t hello-docker .
```

Then run the updated image:

```powershell
docker run hello-docker
```

## Key concepts

| Concept | Description |
|---|---|
| Dockerfile | Instructions for building an image. |
| Image | Packaged application and execution environment. |
| Container | Running instance of an image. |
| Build | Creates an image from a Dockerfile. |
| Run | Creates and starts a container. |
| `.dockerignore` | Excludes unnecessary files from the build context. |

## Project structure

```text
01-hello-docker/
├── .venv/
├── .dockerignore
├── .python-version
├── app.py
├── Dockerfile
├── pyproject.toml
├── README.md
└── uv.lock
```

## Notes

This first exercise deliberately avoids external dependencies, databases and multi-container configurations. The focus is on understanding the relationship between a Dockerfile, an image and a container before introducing more advanced concepts.