
# Start from a lightweight Python 3.12 image
FROM python:3.12-slim

# Set the working directory inside the container
WORKDIR /app

# Copy project configuration and metadata
COPY pyproject.toml uv.lock README.md ./

# Copy source code BEFORE installing the project
COPY src/ src/

# Install uv and use the lockfile to install the project dependencies
# --no-cache-dir uv: installs UV inside the container
# --frozen: do not modify the lockfile
# --no-dev: do not install development dependencies
RUN pip install --no-cache-dir uv \
    && uv sync --frozen --no-dev

# Copy remaining project files
COPY data/ data/
COPY notebooks/ notebooks/

# Create a directory for generated results
RUN mkdir -p outputs

# Default command: run the analysis script when the container starts
CMD ["uv", "run", "--no-sync", "python", "-m", "research_workflow.analyze"]
