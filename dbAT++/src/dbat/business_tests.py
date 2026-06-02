from __future__ import annotations

from typing import Any

from dbat.db import fetch_all
from dbat.models import DbatResult


def _normalize(value: Any) -> Any:
    if isinstance(value, bool):
        return value
    if isinstance(value, (int, float, str)) or value is None:
        return value
    return str(value)


def run_business_tests(db_url: str, assertions: list[dict[str, Any]]) -> list[DbatResult]:
    results: list[DbatResult] = []

    for index, assertion in enumerate(assertions, start=1):
        test_id = assertion.get("id") or f"DBAT-BIZ-{index:03d}"
        name = assertion.get("name") or test_id
        sql = assertion["sql"]

        try:
            rows = fetch_all(db_url, sql)

            if "expected" in assertion:
                actual = _normalize(rows[0][0] if rows and rows[0] else None)
                expected = assertion["expected"]
                passed = actual == expected
            elif "exactRows" in assertion:
                actual = len(rows)
                expected = assertion["exactRows"]
                passed = actual == expected
            elif "minRows" in assertion:
                actual = len(rows)
                expected = f">= {assertion['minRows']}"
                passed = len(rows) >= assertion["minRows"]
            elif "maxRows" in assertion:
                actual = len(rows)
                expected = f"<= {assertion['maxRows']}"
                passed = len(rows) <= assertion["maxRows"]
            else:
                actual = len(rows)
                expected = "query succeeds"
                passed = True

            results.append(
                DbatResult(
                    test_id=test_id,
                    name=name,
                    category="business",
                    status="passed" if passed else "failed",
                    expected=expected,
                    actual=actual,
                    detail=assertion.get("description", ""),
                )
            )
        except Exception as exc:
            results.append(
                DbatResult(
                    test_id=test_id,
                    name=name,
                    category="business",
                    status="failed",
                    expected=assertion.get("expected", "query succeeds"),
                    actual="error",
                    detail=str(exc),
                )
            )

    return results
