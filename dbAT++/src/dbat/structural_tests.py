from __future__ import annotations

from dbat import catalog
from dbat.models import DbatResult
from dbat.schema_parser import TableDef


def run_structural_tests(db_url: str, tables: list[TableDef]) -> list[DbatResult]:
    results: list[DbatResult] = []

    for table in tables:
        exists = catalog.table_exists(db_url, table.name)
        results.append(
            DbatResult(
                test_id=f"DBAT-STRUCT-TABLE-{table.name}",
                name=f"Table exists: {table.name}",
                category="structural",
                status="passed" if exists else "failed",
                expected=True,
                actual=exists,
            )
        )

        if not exists:
            continue

        pk_count = catalog.primary_key_count(db_url, table.name)
        results.append(
            DbatResult(
                test_id=f"DBAT-STRUCT-PK-{table.name}",
                name=f"Primary key exists: {table.name}",
                category="structural",
                status="passed" if pk_count >= 1 else "failed",
                expected=">= 1",
                actual=pk_count,
            )
        )

        actual_fk_count = catalog.foreign_key_count(db_url, table.name)
        results.append(
            DbatResult(
                test_id=f"DBAT-STRUCT-FK-{table.name}",
                name=f"Foreign key count: {table.name}",
                category="structural",
                status="passed" if actual_fk_count >= table.reference_count else "failed",
                expected=f">= {table.reference_count}",
                actual=actual_fk_count,
            )
        )

        for column in table.columns:
            info = catalog.column_info(db_url, table.name, column.name)
            column_exists = info is not None
            results.append(
                DbatResult(
                    test_id=f"DBAT-STRUCT-COLUMN-{table.name}.{column.name}",
                    name=f"Column exists: {table.name}.{column.name}",
                    category="structural",
                    status="passed" if column_exists else "failed",
                    expected=True,
                    actual=column_exists,
                )
            )

            if not info:
                continue

            _, _, is_nullable = info
            if column.not_null:
                not_null_passed = is_nullable == "NO"
                results.append(
                    DbatResult(
                        test_id=f"DBAT-STRUCT-NOTNULL-{table.name}.{column.name}",
                        name=f"Column is not nullable: {table.name}.{column.name}",
                        category="structural",
                        status="passed" if not_null_passed else "failed",
                        expected="NO",
                        actual=is_nullable,
                    )
                )

    return results
