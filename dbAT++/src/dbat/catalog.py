from __future__ import annotations

from dbat.db import fetch_all, fetch_one_value


def table_exists(db_url: str, table_name: str) -> bool:
    return bool(
        fetch_one_value(
            db_url,
            f"""
            SELECT EXISTS (
                SELECT 1
                FROM information_schema.tables
                WHERE table_schema = 'public'
                  AND table_name = '{table_name}'
            )
            """,
        )
    )


def column_info(db_url: str, table_name: str, column_name: str):
    rows = fetch_all(
        db_url,
        f"""
        SELECT data_type, udt_name, is_nullable
        FROM information_schema.columns
        WHERE table_schema = 'public'
          AND table_name = '{table_name}'
          AND column_name = '{column_name}'
        """,
    )
    return rows[0] if rows else None


def primary_key_count(db_url: str, table_name: str) -> int:
    return int(
        fetch_one_value(
            db_url,
            f"""
            SELECT count(*)
            FROM information_schema.table_constraints
            WHERE table_schema = 'public'
              AND table_name = '{table_name}'
              AND constraint_type = 'PRIMARY KEY'
            """,
        )
        or 0
    )


def foreign_key_count(db_url: str, table_name: str) -> int:
    return int(
        fetch_one_value(
            db_url,
            f"""
            SELECT count(*)
            FROM information_schema.table_constraints
            WHERE table_schema = 'public'
              AND table_name = '{table_name}'
              AND constraint_type = 'FOREIGN KEY'
            """,
        )
        or 0
    )


def check_constraint_count(db_url: str, table_name: str) -> int:
    return int(
        fetch_one_value(
            db_url,
            f"""
            SELECT count(*)
            FROM information_schema.table_constraints
            WHERE table_schema = 'public'
              AND table_name = '{table_name}'
              AND constraint_type = 'CHECK'
            """,
        )
        or 0
    )
