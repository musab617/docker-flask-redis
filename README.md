# Visit counter: from Docker Compose to AWS

A small Flask app that counts visits in Redis. Locally, nginx spreads the traffic across three app containers. I also packaged the app as an image, pushed it to Amazon ECR and ran it on ECS with Fargate.

## Local setup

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

```bash
git clone https://github.com/musab617/docker-flask-redis.git
cd docker-flask-redis
docker compose up -d --build
curl localhost:5000/count
```

Each request adds one visit and shows which container answered. The count lives in Redis, so any of the three can take the request. Stop it with `docker compose down`.

## Image

I moved the app to a multi-stage build on Alpine, which took the image from 207 MB to 112 MB. The final stage only holds the virtual environment and `app.py`. It runs as a regular user instead of root, and gunicorn replaces the Flask development server.

## Running on AWS

```mermaid
flowchart LR
    dev[Docker build] -->|push| ecr[Amazon ECR]
    ecr -->|pull| task
    me[My IP] -->|port 5000| task
    subgraph task[ECS task on Fargate]
        web[Flask + gunicorn] --> redis[Redis]
    end
    task --> logs[CloudWatch Logs]
```

- The [task definition](ecs/task-definition.json) describes both containers. Account-specific values are left out of the repo.
- The security group only opened port 5000 to my own IP.
- I signed in to the AWS CLI with temporary credentials, so there are no access keys to leak.
- The task execution role can pull images and write logs, and has no other permissions.

![The app answering from ECS](ecs/app-on-ecs.png)

To see how ECS handles a crash, I stopped the running task. The service noticed that it was one short and started a new one without me doing anything.

![ECS starting a replacement task](ecs/self-healing.png)

I deleted the service after testing, since Fargate is billed for as long as a task runs.

## Keeping the data

The first version lost its count after `docker compose down`, because Redis stored everything inside the container. A named volume and append-only mode fixed that locally.

On ECS, Redis runs inside the task without persistent storage, so the count starts over when the task is replaced. For real use I would move it to Amazon ElastiCache, which would also let several copies of the app share the same count.
