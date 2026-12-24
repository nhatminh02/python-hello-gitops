import os
from fastapi import FastAPI

app = FastAPI(title="Python Hello GitOps")

APP_VERSION = os.getenv("APP_VERSION", "1.0.0")
ENVIRONMENT = os.getenv("ENVIRONMENT", "local")


@app.get("/")
def home():
    return {
        "message": "Hello from Python on Kubernetes!",
        "version": APP_VERSION,
        "environment": ENVIRONMENT,
    }


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/version")
def version():
    return {
        "version": APP_VERSION,
        "environment": ENVIRONMENT,
    }
