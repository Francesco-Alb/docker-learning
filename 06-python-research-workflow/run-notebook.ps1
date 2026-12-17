
docker run --rm -it `                       # Starts an interactive container; removes it when stopped
    -p 127.0.0.1:8888:8888 `                # Maps host port 8888 to container port 8888
    -v "${PWD}/notebooks:/app/notebooks" `  # Shares local notebooks with the container
    -v "${PWD}/src:/app/src" `              # Shares local source code with the container
    -v "${PWD}/data:/app/data" `            # Shares local input data with the container
    -v "${PWD}/outputs:/app/outputs" `      # Shares generated outputs with the local machine
    research-workflow `                     # Uses the research-workflow image
    uv run --no-sync jupyter lab `          # Launches JupyterLab using the image's Python environment
    --ip=0.0.0.0 `                          # Listens on all network interfaces inside the container
    --port=8888 `                           # Runs JupyterLab on container port 8888
    --no-browser `                          # Doesn't attempt to open a browser inside the container
    --allow-root                            # Allows JupyterLab to run as root inside the container
