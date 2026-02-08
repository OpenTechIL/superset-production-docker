# Production ready Superset deployment

## Features

  * Using `valkey` (grate opensource alternative for Redis)
  * Apache Superset version `6.0.0rc4`

## First time


```bash
# Create key and updated files
openssl rand -base64 42

# admin user
podman exec -it superset_app superset fab create-admin \
             --username admin \
             --firstname Superset \
             --lastname Admin \
             --email admin@superset.com \
             --password admin


podman exec -it superset_app superset db upgrade
podman exec -it superset_app superset init

```