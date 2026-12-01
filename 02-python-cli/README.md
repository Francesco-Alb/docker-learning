# 02 — Python CLI Text Cleaner

A simple command-line application that cleans text files by removing empty lines and normalising whitespace. The application is packaged into a Docker image and uses bind mounts to read input files and write output files directly on the host machine.

## Project structure

```text
02-python-cli/
├── data/
│   └── messy.txt
├── output/
│   └── cleaned.txt
├── app.py
├── Dockerfile
├── .dockerignore
├── .python-version
├── pyproject.toml
├── uv.lock
└── README.md
```

## Running the application

Build the Docker image:

```powershell
docker build -t text-cleaner .
```

Run the application:

```powershell
docker run --rm `
    -v "${PWD}/data:/app/data" `
    -v "${PWD}/output:/app/output" `
    text-cleaner data/messy.txt output/cleaned.txt
```

The cleaned file is written to `output/cleaned.txt` on the host machine.

Alternatively, run the application locally using UV:

```powershell
uv run python app.py data/messy.txt output/cleaned.txt
```

## What was implemented

- A Python CLI application using `argparse` to accept input and output file paths.
- A `clean_text()` function to normalise whitespace and remove empty lines.
- File handling using `pathlib`.
- A Dockerfile based on `python:3.12-slim`.
- An `ENTRYPOINT` instruction to make the image behave like an executable command.
- A `.dockerignore` file to exclude unnecessary files from the build context.

## Docker concepts introduced

**Bind mounts:** `-v` maps a directory on the host machine to a directory inside the container. This allows the container to access input files and write output files without copying them into the image.

**ENTRYPOINT vs CMD:** `ENTRYPOINT` defines the executable that runs when the container starts. Arguments supplied to `docker run` are passed to that executable.

**Container lifecycle:** `--rm` automatically removes the container after execution, while the image remains available for subsequent runs.

**Images vs containers:** an image is the packaged application environment; a container is an instance created from that image. Multiple containers can be created from the same image.

## Key takeaway

Docker can package a command-line application and its runtime environment, while bind mounts allow it to work with files stored outside the container. The image is reusable, whereas individual containers can be disposable.