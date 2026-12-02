# 03 — Flask To-Do App

A minimal web-based To-Do application built with Flask and packaged into a Docker image. The application allows users to add and delete tasks through a browser interface.

## Project structure

```text
03-flask-todo/
├── templates/
│   └── index.html
├── app.py
├── Dockerfile
├── .dockerignore
├── .python-version
├── pyproject.toml
├── uv.lock
├── run.ps1
└── README.md
```

## Running the application

Build the Docker image:

```powershell
docker build -t flask-todo .
```

Start the application:

```powershell
docker run --rm -p 5000:5000 flask-todo
```

Open the application in your browser:

http://localhost:5000

Alternatively, use the PowerShell wrapper:

```powershell
.\run.ps1
```

Stop the application with `Ctrl+C`.

For local development without Docker:

```powershell
uv run python app.py
```

## What was implemented

- A minimal Flask application with routes for displaying, adding and deleting tasks.
- An HTML interface rendered through Flask's Jinja templating engine.
- A Python dependency environment managed by UV.
- A Docker image using `python:3.12-slim`.
- A PowerShell wrapper for convenient execution.

## Docker concepts introduced

**Port mapping:** `-p 5000:5000` maps the host's port 5000 to the container's port 5000, allowing external clients such as a browser to access the application.

**EXPOSE:** documents the port used by the application inside the container. It does not publish the port on its own.

**Long-running containers:** unlike command-line applications that execute and exit, web servers remain active to handle incoming requests.

**Network interfaces:** Flask must listen on `0.0.0.0` inside the container to accept connections through Docker's port mapping.

**Application dependencies:** the Docker image installs the dependencies declared in `pyproject.toml` and `uv.lock`.

## Limitations

Tasks are stored in memory and disappear when the application restarts. No database or persistent storage is used.

## Key takeaway

Docker can package and run a web application in an isolated environment, while port mapping makes the application accessible from the host machine's browser.