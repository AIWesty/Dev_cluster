import socket
import os

from fastapi import FastAPI

# Импортируем функцию выполнения запросов и конфиг из нашего файла db.py
from db import execute_query, POSTGRES_HOST, POSTGRES_DB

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
    return {"status": "200 OK"}


@app.get("/config")
def config():
    return {
        "db_host": POSTGRES_HOST,
        "db_name": POSTGRES_DB,
        "environment": os.getenv("ENV", "local")
    }


@app.get("/db")
def db_check(): 
    result = execute_query("SELECT version();", fetch_all=False)
    return {
        "status": "connected",
        "db_version": result["version"] if result else None
    }