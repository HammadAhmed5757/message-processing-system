<<<<<<< Updated upstream
# message-processing-system
Python message processing system using Docker, RabbitMQ and PostgreSQL
=======
# Message Processing System

A Python-based message processing system using Docker,
Docker Compose and RabbitMQ.

## Technologies

- Python 3.12
- RabbitMQ
- Pika
- Docker
- Docker Compose
- Git Flow

## Architecture

Publisher --> RabbitMQ --> Consumer

## Project Structure

- Dockerfile: Builds the Python application image.
- docker-compose.base.yml: Manages infrastructure.
- docker-compose.yml: Manages application services.
- .env.example: Sample environment configuration.
- requirements.txt: Python dependencies.
- publisher.py: Publishes messages to RabbitMQ.
- consumer.py: Receives and processes messages.

## Prerequisites

- Git
- Docker
- Docker Compose

## Environment Setup

Create a .env file using .env.example as a template.
Configure your RabbitMQ credentials.

## Start the Application

```bash
docker compose -f docker-compose.base.yml -f docker-compose.yml up -d --build
```

## Publish a Message

```bash
docker compose -f docker-compose.base.yml -f docker-compose.yml run --rm publisher
```

## View Consumer Logs

```bash
docker compose -f docker-compose.base.yml -f docker-compose.yml logs -f consumer
```

## RabbitMQ Management Dashboard

http://localhost:15672

## Stop the Application

```bash
docker compose -f docker-compose.base.yml -f docker-compose.yml down
```

## Upcoming Features

- PostgreSQL database integration
- SQLAlchemy ORM
- Persistent message storage
- Duplicate message prevention
>>>>>>> Stashed changes
