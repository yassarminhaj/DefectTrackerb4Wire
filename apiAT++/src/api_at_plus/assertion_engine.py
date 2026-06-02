from dataclasses import dataclass
from typing import Any


@dataclass
class CheckResult:
    check: str
    status: str
    message: str = ""


def evaluate_expected(case: dict, response, assertion_context: dict | None = None) -> tuple[str, list[CheckResult]]:
    expected = case.get("expectedResponse", {})
    checks: list[CheckResult] = []
    expected_status = expected.get("statusCode")
    if response.status_code == expected_status:
        checks.append(CheckResult(f"Status code is {expected_status}", "passed"))
    else:
        checks.append(CheckResult(f"Status code is {expected_status}", "failed", f"Actual status code was {response.status_code}."))

    context = assertion_context or {}
    for check in expected.get("checks", []):
        checks.append(evaluate_check(check, response.body, context))

    if any(c.status == "failed" for c in checks):
        return "failed", checks
    return "passed", checks


def evaluate_check(check: dict, body: Any, context: dict) -> CheckResult:
    label = check.get("label") or _default_label(check)
    check_type = check.get("type")
    try:
        if check_type == "exists":
            value = _select(body, check["path"])
            passed = value is not _MISSING
            return CheckResult(label, "passed" if passed else "failed", "" if passed else f"Missing path: {check['path']}")

        if check_type == "notExists":
            value = _select(body, check["path"])
            passed = value is _MISSING
            return CheckResult(label, "passed" if passed else "failed", f"Path exists: {check['path']}" if not passed else "")

        if check_type == "equals":
            actual = _select(body, check["path"])
            expected = _resolve_expected(check.get("expected"), context)
            passed = actual == expected
            return CheckResult(label, "passed" if passed else "failed", f"Expected {expected!r}, actual {actual!r}.")

        if check_type == "notEquals":
            actual = _select(body, check["path"])
            expected = _resolve_expected(check.get("expected"), context)
            passed = actual != expected
            return CheckResult(label, "passed" if passed else "failed", f"Unexpected value {actual!r}.")

        if check_type == "contains":
            actual = _select(body, check["path"])
            expected = _resolve_expected(check.get("expected"), context)
            passed = isinstance(actual, (str, list)) and expected in actual
            return CheckResult(label, "passed" if passed else "failed", f"{actual!r} does not contain {expected!r}.")

        if check_type == "in":
            actual = _select(body, check["path"])
            values = [_resolve_expected(v, context) for v in check.get("values", [])]
            passed = actual in values
            return CheckResult(label, "passed" if passed else "failed", f"{actual!r} was not in {values!r}.")

        if check_type == "type":
            actual = _select(body, check["path"])
            passed = _matches_type(actual, check.get("expectedType"))
            return CheckResult(label, "passed" if passed else "failed", f"Actual value {actual!r} did not match type {check.get('expectedType')}.")

        if check_type == "isNull":
            actual = _select(body, check["path"])
            passed = actual is None
            return CheckResult(label, "passed" if passed else "failed", f"Actual value was {actual!r}.")

        if check_type == "isNotNull":
            actual = _select(body, check["path"])
            passed = actual is not None and actual is not _MISSING
            return CheckResult(label, "passed" if passed else "failed", f"Actual value was {actual!r}.")

        if check_type == "arrayMinLength":
            actual = _select(body, check["path"])
            minimum = int(check.get("minimum", 1))
            passed = isinstance(actual, list) and len(actual) >= minimum
            return CheckResult(label, "passed" if passed else "failed", f"Array length was {len(actual) if isinstance(actual, list) else 'not an array'}, expected >= {minimum}.")

        if check_type == "arrayLength":
            actual = _select(body, check["path"])
            expected = int(check.get("expected", 0))
            passed = isinstance(actual, list) and len(actual) == expected
            return CheckResult(label, "passed" if passed else "failed", f"Array length was {len(actual) if isinstance(actual, list) else 'not an array'}, expected {expected}.")

        if check_type == "allItemsEqual":
            items = _select(body, check["path"])
            field = check.get("field")
            expected = _resolve_expected(check.get("expected"), context)
            passed = isinstance(items, list) and all(_field_value(item, field) == expected for item in items)
            return CheckResult(label, "passed" if passed else "failed", f"At least one item did not have {field}={expected!r}.")

        if check_type == "allItemsContain":
            items = _select(body, check["path"])
            field = check.get("field")
            expected = _resolve_expected(check.get("expected"), context)
            passed = isinstance(items, list) and all(expected in str(_field_value(item, field) or "") for item in items)
            return CheckResult(label, "passed" if passed else "failed", f"At least one item did not contain {expected!r} in {field}.")

        if check_type == "existsAll":
            missing = [path for path in check.get("paths", []) if _select(body, path) is _MISSING]
            passed = not missing
            return CheckResult(label, "passed" if passed else "failed", f"Missing paths: {', '.join(missing)}")

        if check_type == "emptyBody":
            passed = body in (None, "", {}, [])
            return CheckResult(label, "passed" if passed else "failed", f"Actual body was {body!r}.")

        return CheckResult(label, "failed", f"Unsupported executable check type: {check_type}")
    except Exception as exc:
        return CheckResult(label, "failed", str(exc))


class _Missing:
    pass


_MISSING = _Missing()


def _default_label(check: dict) -> str:
    path = check.get("path") or ", ".join(check.get("paths", []))
    return f"{check.get('type', 'check')} {path}".strip()


def _resolve_expected(value: Any, context: dict) -> Any:
    if isinstance(value, str) and value.startswith("$context."):
        return _select(context, "$." + value[len("$context."):])
    return value


def _matches_type(value: Any, expected_type: str | None) -> bool:
    type_map = {
        "array": list,
        "object": dict,
        "string": str,
        "integer": int,
        "number": (int, float),
        "boolean": bool,
    }
    if expected_type == "null":
        return value is None
    expected = type_map.get(expected_type or "")
    return isinstance(value, expected) if expected else False


def _field_value(item: Any, field: str | None) -> Any:
    if field in (None, "", "$"):
        return item
    if isinstance(item, dict):
        return _select(item, "$." + field)
    return _MISSING


def _select(payload: Any, path: str) -> Any:
    if path == "$":
        return payload
    if not path.startswith("$."):
        raise ValueError(f"Only simple JSON paths are supported: {path}")
    current = payload
    for part in path[2:].split("."):
        if current is _MISSING:
            return _MISSING
        if isinstance(current, dict):
            current = current.get(part, _MISSING)
        elif isinstance(current, list):
            try:
                current = current[int(part)]
            except (ValueError, IndexError):
                return _MISSING
        else:
            return _MISSING
    return current
