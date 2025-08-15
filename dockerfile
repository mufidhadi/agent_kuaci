# Install uv
FROM python:3.12-slim AS builder
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

# Change the working directory to the `app` directory
WORKDIR /app

# Install dependencies
RUN --mount=type=cache,target=/root/.cache/uv \
    --mount=type=bind,source=uv.lock,target=uv.lock \
    --mount=type=bind,source=pyproject.toml,target=pyproject.toml \
    uv sync --locked --no-install-project --no-editable


# Copy the project into the intermediate image
ADD . /app

# change the content from .env SSL_CERT_FILE to /etc/ssl/certs/ca-certificates.crt
RUN sed -i 's/SSL_CERT_FILE=.*/SSL_CERT_FILE=\/etc\/ssl\/certs\/ca-certificates.crt/' .env

# Sync the project
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --locked --no-editable

# FROM python:3.12-slim

# Run the application
CMD ["uv", "run", "main.py"]