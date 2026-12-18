# Starts an interactive container; removes it when stopped.
# Maps host port 8888 to container port 8888.
# Mounts notebooks, source code, data and outputs.
# Launches JupyterLab inside the container.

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
