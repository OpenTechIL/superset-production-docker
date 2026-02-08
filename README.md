# Production Ready Superset Deployment

This repository provides a production-ready setup for [Apache Superset](https://superset.apache.org/) using Podman Compose, featuring **Valkey** (a high-performance Redis alternative) and a custom visualization plugin starter.

## Features

- **Apache Superset 6.0.0rc4**: Latest release candidate with modern features.
- **Valkey Integration**: Open-source, high-performance key-value store replacing Redis.
- **Custom Plugin Support**: Includes a starter template (`learn-ext-01`) for building custom visualizations.
- **Production Config**: Tuned `superset_config.py` and `docker-compose.yml`.

## Prerequisites

- [Podman](https://podman.io/) & [Podman Compose](https://github.com/containers/podman-compose)
- [Node.js](https://nodejs.org/) (v16+, only for plugin development)

## Getting Started

### 1. Setup Environment
Generate a secure secret key and start the services.

```bash
# Generate a random secret key
openssl rand -base64 42
# Copy this key and set it as SUPERSET_SECRET_KEY in docker-compose.yml or .env if used.
# (Default in docker-compose.yml is for dev/test only!)

# Start the stack
podman-compose up --build -d
```

### 2. Initialize Superset
Once the containers are running, initialize the database and create an admin user.

```bash
# Create admin user
podman-compose exec superset superset fab create-admin \
             --username admin \
             --firstname Superset \
             --lastname Admin \
             --email admin@superset.com \
             --password admin

# Upgrade database schema
podman-compose exec superset superset db upgrade

# Initialize roles and permissions
podman-compose exec superset superset init
```

Access Superset at [http://localhost:8088](http://localhost:8088) and login with `admin` / `admin`.

## Architecture

- **superset**: The main web server (Gunicorn).
- **superset-worker**: Celery worker for async tasks (queries, reports).
- **superset-beat**: Celery beat for scheduling tasks.
- **db**: PostgreSQL database for Superset metadata.
- **valkey**: Caching layer and Celery broker (Redis compatible).
- **db-admin**: pgAdmin4 for database management (Port 8081).


## Documentation

- [Apache Superset Documentation](https://superset.apache.org/docs/intro)
- [Valkey Documentation](https://valkey.io/)
- [Superset Custom Viz Plugins](https://superset.apache.org/docs/contributing/howtos/#creating-a-simple-hello-world-viz-plugin)