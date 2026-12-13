FROM python:alpine3.24
COPY --from=ghcr.io/astral-sh/uv:0.11 /uv /uvx /bin/

RUN apk add --no-cache git

WORKDIR /app

COPY pyproject.toml .
COPY uv.lock .

COPY src src

RUN uv sync --frozen

CMD ["uv", "run", "fastapi", "run", "./src/backend/main.py", "--port", "8000"]