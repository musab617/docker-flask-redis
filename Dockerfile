# Stage 1: install the Python packages
FROM python:3.12-alpine AS builder
RUN python -m venv /venv
COPY requirements.txt .
RUN /venv/bin/pip install --no-cache-dir -r requirements.txt

# Stage 2: only what the app needs to run
FROM python:3.12-alpine
WORKDIR /app
RUN adduser -D appuser
COPY --from=builder /venv /venv
COPY app.py .
USER appuser
EXPOSE 5000
CMD ["/venv/bin/gunicorn", "--bind", "0.0.0.0:5000", "app:app"]
