from __future__ import annotations

from pathlib import Path
from urllib.parse import urlparse, urlunparse

import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT


def connect(db_url: str):
    return psycopg2.connect(db_url)


def mask_db_url(db_url: str) -> str:
    parsed = urlparse(db_url)
    if not parsed.password:
        return db_url

    user_info = parsed.username or ""
    if parsed.password:
        user_info = f"{user_info}:***"

    netloc = user_info
    if parsed.hostname:
        netloc += f"@{parsed.hostname}"
    if parsed.port:
        netloc += f":{parsed.port}"

    return urlunparse(parsed._replace(netloc=netloc))


def admin_url_for(db_url: str) -> tuple[str, str]:
    parsed = urlparse(db_url)
    db_name = parsed.path.lstrip("/")
    admin_parsed = parsed._replace(path="/postgres")
    return urlunparse(admin_parsed), db_name


def recreate_database(db_url: str) -> None:
    admin_url, db_name = admin_url_for(db_url)
    if not db_name:
        raise ValueError("Database name is required in --db-url.")

    conn = connect(admin_url)
    conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
    try:
        with conn.cursor() as cursor:
            cursor.execute(
                """
                SELECT pg_terminate_backend(pid)
                FROM pg_stat_activity
                WHERE datname = %s
                  AND pid <> pg_backend_pid()
                """,
                (db_name,),
            )
            cursor.execute(f'DROP DATABASE IF EXISTS "{db_name}"')
            cursor.execute(f'CREATE DATABASE "{db_name}"')
    finally:
        conn.close()


def execute_sql_file(db_url: str, path: Path) -> None:
    sql = path.read_text(encoding="utf-8")
    conn = connect(db_url)
    try:
        with conn:
            with conn.cursor() as cursor:
                cursor.execute(sql)
    finally:
        conn.close()


def fetch_all(db_url: str, sql: str) -> list[tuple]:
    conn = connect(db_url)
    try:
        with conn:
            with conn.cursor() as cursor:
                cursor.execute(sql)
                if cursor.description is None:
                    return []
                return cursor.fetchall()
    finally:
        conn.close()


def fetch_one_value(db_url: str, sql: str):
    rows = fetch_all(db_url, sql)
    if not rows:
        return None
    if not rows[0]:
        return None
    return rows[0][0]
