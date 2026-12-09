# 04 — Flask + PostgreSQL

A persistent To-Do web application built with Flask and PostgreSQL. Both services run in separate Docker containers and are managed together using Docker Compose.

## Project structure

```text
04-flask-postgres/
├── templates/
│   └── index.html
├── .env
├── .env.example
├── .dockerignore
├── .gitignore
├── .python-version
├── app.py
├── compose.yaml
├── Dockerfile
├── pyproject.toml
├── uv.lock
└── README.md
```

## Running the application

Create a local `.env` file using `.env.example` as a template.

Build and start the application:

```powershell
docker compose up --build
```

Open the application:

http://localhost:5000

Alternatively:

```powershell
.\run.ps1
```

Stop and remove the containers:

```powershell
docker compose down
```

Start again in the background:

```powershell
docker compose up -d
```

Remove containers and the database volume (destructive):

```powershell
docker compose down -v
```

## Architecture

The application consists of two services:

**Web:** A Flask application that handles HTTP requests and interacts with PostgreSQL through SQLAlchemy.

**Database:** A PostgreSQL instance responsible for storing tasks.

The services communicate through a Docker-managed network. PostgreSQL is accessible to Flask using the service name `db`.

A named Docker volume (`postgres_data`) stores database files independently of the database container's lifecycle.

## What was implemented

- A Flask To-Do application with task creation and deletion.
- SQLAlchemy integration for database operations.
- PostgreSQL as the persistent data store.
- Psycopg as the PostgreSQL driver.
- Environment-based database configuration.
- A Dockerfile for the Flask application.
- A Compose configuration defining the web and database services.
- A named volume for persistent database storage.
- A healthcheck to ensure PostgreSQL is ready before Flask starts.

## Docker concepts introduced

**Docker Compose:** Defines and manages multiple services belonging to the same application through a single YAML configuration file.

**Multi-container applications:** Different components run in separate containers. Each service has its own responsibilities and dependencies.

**Container networking:** Compose automatically creates a network connecting the services. Containers can communicate using their service names.

**Environment variables:** Allow configuration values, such as database credentials and connection strings, to be passed into containers without hardcoding them into the application.

**Named volumes:** Provide persistent storage that survives container removal and recreation.

**Healthchecks:** Allow Docker to monitor service health. Compose can wait for a dependency to become healthy before starting another service.

**SQLAlchemy:** Provides an object-relational mapping (ORM) layer, allowing Python code to interact with database tables through classes and objects.

## Important distinction: containers and volumes

Containers are disposable instances of images. Named volumes are independent storage resources.

Running `docker compose down` removes the containers and network but preserves named volumes.

Running `docker compose down -v` also removes the volumes and permanently deletes the associated database data.

## Key takeaway

Docker Compose makes it straightforward to manage applications consisting of multiple services. Containers can be independently built and replaced, while named volumes preserve the data that needs to survive their lifecycle.