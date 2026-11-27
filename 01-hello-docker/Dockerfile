# 1. Start from an image that already includes Python
FROM python:3.12-slim

# 2. Set the working directory inside the container
WORKDIR /app

# 3. Copy our application into the container
COPY app.py .

# 4. Define the command executed when the container starts
CMD ["python", "app.py"]