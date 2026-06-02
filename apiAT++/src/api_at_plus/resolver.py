import re
from copy import deepcopy
from typing import Any


TOKEN = re.compile(r"\{\{\s*([^}]+?)\s*\}\}")


def get_path(context: dict, dotted_path: str) -> Any:
    current: Any = context
    for part in dotted_path.split("."):
        if isinstance(current, dict) and part in current:
            current = current[part]
        else:
            raise KeyError(f"Variable not found: {dotted_path}")
    return current


def set_path(context: dict, dotted_path: str, value: Any) -> None:
    current = context
    parts = dotted_path.split(".")
    for part in parts[:-1]:
        current = current.setdefault(part, {})
    current[parts[-1]] = value


def resolve_value(value: Any, context: dict) -> Any:
    if isinstance(value, dict):
        return {k: resolve_value(v, context) for k, v in value.items()}
    if isinstance(value, list):
        return [resolve_value(v, context) for v in value]
    if not isinstance(value, str):
        return value

    whole = TOKEN.fullmatch(value)
    if whole:
        return get_path(context, whole.group(1))

    def repl(match):
        found = get_path(context, match.group(1))
        return "" if found is None else str(found)

    return TOKEN.sub(repl, value)


def resolve_object(obj: Any, context: dict) -> Any:
    return resolve_value(deepcopy(obj), context)


def json_path(payload: Any, path: str) -> Any:
    if path == "$":
        return payload
    if not path.startswith("$."):
        raise ValueError(f"Only simple JSON paths are supported: {path}")
    current = payload
    for part in path[2:].split("."):
        if isinstance(current, dict):
            current = current[part]
        elif isinstance(current, list):
            current = current[int(part)]
        else:
            raise KeyError(path)
    return current
