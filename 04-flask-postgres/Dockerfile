
FROM python:3.12-slim

WORKDIR /app

COPY pyproject.toml uv.lock ./

RUN pip install --no-cache-dir uv \
    && uv sync --frozen --no-dev --no-install-project

COPY app.py .
COPY templates/ templates/

EXPOSE 5000

CMD ["uv", "run", "--no-sync", "python", "app.py"]