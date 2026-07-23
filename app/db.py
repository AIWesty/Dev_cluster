import os
from typing import Any

import psycopg
from psycopg.rows import dict_row
from fastapi import HTTPException

# Настройки подключения к БД из переменных окружения
POSTGRES_HOST = os.getenv("POSTGRES_HOST", "localhost")
POSTGRES_PORT = os.getenv("POSTGRES_PORT", "5432")
POSTGRES_DB = os.getenv("POSTGRES_DB", "devops")
POSTGRES_USER = os.getenv("POSTGRES_USER", "postgres")
POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD", "postgres")

DB_URI = f"postgresql://{POSTGRES_USER}:{POSTGRES_PASSWORD}@{POSTGRES_HOST}:{POSTGRES_PORT}/{POSTGRES_DB}"


def execute_query(query: str, params: tuple | dict | None = None, fetch_all: bool = True) -> Any:
    """Универсальная функция для выполнения SQL-запросов."""
    try:
        with psycopg.connect(DB_URI, row_factory=dict_row) as conn:
            cur = conn.execute(query, params)
            
            if cur.description is None:
                return {"status": "success"}

            return cur.fetchall() if fetch_all else cur.fetchone()

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")