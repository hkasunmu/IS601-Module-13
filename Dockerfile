
FROM python:3.11-slim-bookworm AS builder

WORKDIR /build

COPY requirements.txt ./requirements.txt

RUN python -m venv /opt/venv \
    && /opt/venv/bin/python -m pip install \
       --no-cache-dir -r requirements.txt \
    && rm -rf \
       /opt/venv/lib/python3.11/site-packages/pip \
       /opt/venv/lib/python3.11/site-packages/pip-*.dist-info \
       /opt/venv/lib/python3.11/site-packages/setuptools \
       /opt/venv/lib/python3.11/site-packages/setuptools-*.dist-info \
       /opt/venv/lib/python3.11/site-packages/wheel \
       /opt/venv/lib/python3.11/site-packages/wheel-*.dist-info


FROM python:3.11-slim-bookworm AS runtime

ENV PATH="/opt/venv/bin:${PATH}" \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

RUN apt-get update \
    && apt-get upgrade -y \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

RUN rm -rf \
       /usr/local/lib/python3.11/site-packages/pip \
       /usr/local/lib/python3.11/site-packages/pip-*.dist-info \
       /usr/local/lib/python3.11/site-packages/setuptools \
       /usr/local/lib/python3.11/site-packages/setuptools-*.dist-info \
       /usr/local/lib/python3.11/site-packages/wheel \
       /usr/local/lib/python3.11/site-packages/wheel-*.dist-info \
       /usr/local/lib/python3.11/ensurepip

COPY --from=builder /opt/venv /opt/venv

WORKDIR /code

COPY app/ ./app/
COPY tests/ ./tests/

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
