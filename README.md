# Docker Learning 🐋

A hands-on repository for learning Docker through small, independent applications.

## Objective

The goal is to develop a practical understanding of Docker and containerisation by building simple applications, packaging them into Docker images, and running them in isolated environments.

## Projects

| Project              | Description                       | Concepts                            |
| -------------------- | --------------------------------- | ----------------------------------- |
| [`01-hello-docker`](./01-hello-docker/)    | Minimal Python application        | Images, containers, Dockerfile      |
| [`02-python-cli`](./02-python-cli)      | Text-processing CLI application   | Volumes, file access                |
| [`03-flask-todo`](./03-flask-todo)      | Simple web-based TODO application | Ports, web applications             |
| [`04-flask-postgres`](./04-flask-postgres)  | TODO application with PostgreSQL  | Docker Compose, networks, volumes   |
| [`05-fastapi-service`](./05-fastapi-service) | Simple text-processing API        | API services, environment variables |
| [`06-python-research-workflow`](./06-python-research-workflow/) | Python text-analysis and notebook workflow | JupyterLab, UV, Docker, bind mounts |

## Tools

- **Docker Desktop:** Container runtime and management.
- **Docker Compose:** Multi-container application management.
- **Python:** Application development.
- **UV:** Python dependency and virtual environment management.
- **Git:** Version control.

## Learning approach

Each project is developed incrementally, starting with a working local application before introducing Docker. The repository prioritises practical understanding, reproducibility and simplicity over unnecessary complexity.