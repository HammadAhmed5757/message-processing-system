# Message Processing System

A Dockerized Python application that publishes messages
through RabbitMQ and stores them in PostgreSQL using SQLAlchemy.

## Technology Stack

- Python 3.12
- Docker
- Docker Compose
- RabbitMQ
- PostgreSQL 17
- Pika
- SQLAlchemy
- Psycopg
- Git and Git Flow

## Architecture

Publisher → RabbitMQ → Consumer → SQLAlchemy → PostgreSQL

## Project Structure

| File | Purpose |
|---|---|
| Dockerfile | Builds the Python application image |
| docker-compose.base.yaml | Manages RabbitMQ and PostgreSQL |
| docker-compose.yaml | Manages publisher and consumer |
| .env.example | Environment configuration template |
| requirements.txt | Python dependencies |
| publisher.py | Publishes messages |
| consumer.py | Receives and stores messages |

## Environment Setup

Copy the environment template:

```bash
cp .env.example .env
```

Configure your credentials inside .env.

For Linux, configure:

```dotenv
COMPOSE_FILE=docker-compose.base.yaml:docker-compose.yaml
```

For Windows, use a semicolon instead of a colon.

## Start the System

```bash
docker compose up -d --build
```

## Publish a Message

```bash
docker compose run --rm publisher
```

## View Consumer Logs

```bash
docker compose logs -f consumer
```

## Access PostgreSQL

```bash
docker compose exec postgres sh -c 'psql -U "$POSTGRES_USER" -d "$POSTGRES_DB"'
```

View stored messages:

```sql
SELECT * FROM messages;
```

## Features

- Containerized application
- Environment-based configuration
- Persistent database storage
- Durable RabbitMQ queues
- Manual message acknowledgement
- Duplicate message prevention
- Database transaction management
- Service health checks

## Stop the System

```bash
docker compose down
```