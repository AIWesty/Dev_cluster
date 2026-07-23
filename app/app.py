from fastapi import FastAPI
import socket
import os

app = FastAPI()

@app.get("/")
def root():
    return {
        "message": "DevOps Lab",
        "hostname": socket.gethostname(),
        "environment": os.getenv("ENV", "local")
    }

@app.get("/health")
def health():
    return {
        "status": "200 OK"
    }