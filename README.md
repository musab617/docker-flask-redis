# Visit counter with Flask, Redis, nginx and Docker Compose

A small web app that counts visits. nginx spreads the traffic across three Flask containers, and Redis stores the count.

## Architecture

```mermaid
flowchart LR
    Browser -->|port 5000| nginx
    nginx --> web1[Flask 1]
    nginx --> web2[Flask 2]
    nginx --> web3[Flask 3]
    web1 --> Redis
    web2 --> Redis
    web3 --> Redis
    Redis --> Volume[(redis-data)]
```

## Run it

```bash
git clone https://github.com/musab617/docker-flask-redis.git
cd docker-flask-redis
docker compose up -d --build
```

- http://localhost:5000 shows a welcome message
- http://localhost:5000/count adds one visit and shows which container answered

Stop it with `docker compose down`. The count is kept in the volume.

## What it shows

- **Load balancing:** nginx sends requests to the Flask containers in turn
- **Stateless app:** the count lives in Redis, so any Flask container can answer
- **Persistent data:** a named volume keeps the count when containers are removed
- **Configuration:** the Redis address comes from environment variables

## A problem I solved

The counter went back to 1 after `docker compose down`, because Redis stored its data inside the container. I added a named volume and turned on append-only mode. The count then survived a full restart.

## Smaller and safer image

I moved the app to a multi-stage build on Alpine, which took the image from 207 MB to 112 MB. The final stage only holds the virtual environment and `app.py`. The container runs as a regular user instead of root, and gunicorn replaces the Flask development server.
