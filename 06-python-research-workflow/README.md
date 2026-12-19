# Python Research Workflow

A simple Python research project demonstrating how to organise reusable code, Jupyter notebooks, data, and outputs in a reproducible development environment using Python, UV, and Docker.

## Project structure

```text
06-python-research-workflow/
├── .devcontainer/
│   └── devcontainer.json
├── data/
│   └── texts.csv
├── notebooks/
│   └── 01-exploration.ipynb
├── outputs/
├── src/
│   └── research_workflow/
│       ├── __init__.py
│       ├── analyze.py
│       └── text_analysis.py
├── .dockerignore
├── .python-version
├── Dockerfile
├── pyproject.toml
├── uv.lock
├── run-notebook.ps1
└── README.md
```

## What's included

- **src/**: reusable Python code for text analysis.
- **notebooks/**: Jupyter notebooks for interactive exploration.
- **data/**: input datasets.
- **outputs/**: generated results.
- **Dockerfile**: defines the containerised research environment.
- **.devcontainer/**: configures VS Code Dev Containers to use the Docker environment.
- **UV**: manages Python dependencies, virtual environments, and project installation.

## Run locally

Install dependencies and create a local virtual environment:

```bash
uv sync
```

Run the analysis:

```bash
uv run python -m research_workflow.analyze
```

Launch JupyterLab:

```bash
uv run jupyter lab
```

The local environment is managed separately from the Docker environment.

## Run with VS Code Dev Containers (recommended)

Dev Containers allow VS Code to use Docker as its complete development environment. The project includes a `.devcontainer/devcontainer.json` configuration that uses the existing Dockerfile.

### Requirements

- Docker Desktop
- Visual Studio Code
- Microsoft Dev Containers extension

### Getting started

1. Clone the repository and open the project folder in VS Code.
2. Open the Command Palette (`Ctrl + Shift + P`).
3. Select **Dev Containers: Reopen in Container**.
4. VS Code builds the image, creates the container, mounts the project workspace, and configures the development environment.

The Python and Jupyter extensions are configured in `devcontainer.json` and installed inside the container.

Once the container is running, the VS Code terminal, Python interpreter, debugger, and Jupyter notebooks operate within the Linux environment.

### Virtual environments

The project uses separate virtual environments for local Windows development and containerised Linux development:

- **Local environment:** `.venv/`, created and managed by UV on the host machine.
- **Docker environment:** `/opt/venv`, created and managed by UV inside the container.

Both environments use the same `pyproject.toml` and `uv.lock` files, which are shared through the workspace mount.

To add a dependency, run the following command in the VS Code terminal while connected to the Dev Container:

```bash
uv add package-name
```

This updates the project dependency files and installs the package in the container environment. To update the local Windows environment afterwards, run:

```powershell
uv sync
```

When dependencies or the Docker configuration change, the Dev Container can be rebuilt using **Dev Containers: Rebuild Container** from the Command Palette.

The virtual environments are independent, so changes to one environment do not automatically install packages in the other.

## Run with Docker directly

Dev Containers are optional. The project can also be built and executed using standard Docker commands, without the VS Code extension.

Build the image:

```bash
docker build -t research-workflow .
```

Run the analysis:

```bash
docker run --rm research-workflow
```

To save the generated results in the local `outputs/` directory, mount it as a volume:

```powershell
docker run --rm -v "${PWD}/outputs:/app/outputs" research-workflow
```

### Running JupyterLab in Docker

To launch JupyterLab inside the Docker container while keeping project files accessible from the local machine, run:

```powershell
docker run --rm -it `
    -p 127.0.0.1:8888:8888 `
    -v "${PWD}/notebooks:/app/notebooks" `
    -v "${PWD}/src:/app/src" `
    -v "${PWD}/data:/app/data" `
    -v "${PWD}/outputs:/app/outputs" `
    research-workflow `
    uv run --no-sync jupyter lab `
    --ip=0.0.0.0 `
    --port=8888 `
    --no-browser `
    --allow-root
```

Open the URL printed in the terminal to access JupyterLab.

The port mapping `127.0.0.1:8888:8888` makes JupyterLab accessible only from the local machine. Docker can also publish the port using `-p 8888:8888`, which makes it accessible through other host network interfaces and may allow other devices on the same local network to reach it.

This project uses `127.0.0.1:8888:8888` because JupyterLab is intended to be accessed from the local machine only. Restricting the published port provides an additional layer of protection, alongside JupyterLab's token-based authentication.

The `--ip=0.0.0.0` option is still necessary: it makes JupyterLab listen on all network interfaces **inside the container**, allowing Docker to forward the connection. The host-side port mapping determines which interfaces can access it from outside the container.

The bind mounts (`-v`) share the project folders between the host and container. Changes made to notebooks, source files, and data are therefore reflected on both sides. Generated files in `outputs/` are also saved directly to the local project folder.

## Key concepts

This project demonstrates how Docker can provide a consistent environment for research workflows, not just web applications.

The Python package in `src/` separates reusable code from exploratory notebook work. UV manages dependencies and installs the project as a package, while Docker provides an isolated Linux environment in which the project can run.

Bind mounts connect local directories to the container, allowing notebooks, source files, datasets, and outputs to be accessed without rebuilding the image every time they change.

Dev Containers extend this workflow by integrating Docker directly into VS Code. The project workspace is mounted automatically, while the development tools and Python environment operate inside the container.

The dependency definitions (`pyproject.toml` and `uv.lock`) remain part of the project and are shared between local and containerised development. The actual virtual environments remain separate because Windows and Linux require different executables and binaries.

## Learning objective

Understand how to combine Python project organisation, dependency management, Jupyter notebooks, Docker, and VS Code Dev Containers to create a reproducible and portable research workflow.