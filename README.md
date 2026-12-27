# CI Failure Lab

A small Flask API with a GitHub Actions pipeline that is broken on purpose.

The `main` branch passes. Each `failure/...` branch contains one deliberate
mistake, so its failed run has a known cause. The logs are used to test a tool
that finds the cause of CI failures.

## Pipeline
Install, lint, test, then build a Docker image.

## Run it locally
```
python3 -m venv .venv
.venv/bin/pip install -r requirements-dev.txt
STORE_REGION=us-east-1 .venv/bin/python -m pytest
STORE_REGION=us-east-1 .venv/bin/gunicorn "app.main:create_app()"
```
