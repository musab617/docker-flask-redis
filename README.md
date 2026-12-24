# Visit counter with Flask, Redis and Docker Compose

A small web app that counts visits. Flask serves the pages, and Redis stores the count. Each part runs in its own container.

## Architecture

Browser -> Flask (port 5000) -> Redis (port 6379)

## Run it

```bash
git clone https://github.com/musab617/docker-flask-redis.git
cd docker-flask-redis
docker compose up -d --build
```

- http://localhost:5000 shows a welcome message
- http://localhost:5000/count adds one visit and shows the total

Stop it with `docker compose down`.

## Configuration

| Variable | Purpose | Value in Compose |
|---|---|---|
| REDIS_HOST | Name of the Redis service | redis |
| REDIS_PORT | Redis port | 6379 |

## Next steps

- Keep the count when the containers are removed
- Run several Flask containers behind nginx

