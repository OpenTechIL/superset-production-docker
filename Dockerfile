FROM apache/superset:6.0.0rc4

USER root

COPY requirements.txt /tmp/requirements.txt

RUN . /app/.venv/bin/activate && \
    uv pip install -r /tmp/requirements.txt

USER superset

