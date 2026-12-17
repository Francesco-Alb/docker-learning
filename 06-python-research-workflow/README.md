# Python Research Workflow

A simple Python research project demonstrating how to organise reusable code, Jupyter notebooks, data, and outputs in a Docker-compatible environment.

## Project structure

```text
06-python-research-workflow/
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
- **UV**: manages Python dependencies and project installation.

## Run locally

Install dependencies:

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

## Run with Docker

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

Both configurations work, but this project uses `127.0.0.1:8888:8888` because JupyterLab is intended to be accessed from the local machine only. Restricting the published port provides an additional layer of protection, alongside JupyterLab's token-based authentication.

The `--ip=0.0.0.0` option is still necessary: it makes JupyterLab listen on all network interfaces **inside the container**, allowing Docker to forward the connection. The host-side port mapping determines which interfaces can access it from outside the container.

The bind mounts (`-v`) share the project folders between the host and container. Changes made to notebooks, source files, and data are therefore reflected on both sides. Generated files in `outputs/` are also saved directly to the local project folder.

## Key concepts

This project demonstrates how Docker can provide a consistent environment for research workflows, not just web applications.

The Python package in `src/` separates reusable code from exploratory notebook work. UV manages dependencies and installs the project as a package, while Docker packages the environment and code into an image.

Bind mounts connect local directories to the container, allowing notebooks, source files, datasets, and outputs to be accessed without rebuilding the image every time they change.

## Learning objective

Understand how to combine Python project organisation, dependency management, Jupyter notebooks, and Docker in a reproducible research workflow.