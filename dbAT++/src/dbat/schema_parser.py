from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class ColumnDef:
    name: str
    raw_type: str
    not_null: bool
    references: bool


@dataclass
class TableDef:
    name: str
    columns: list[ColumnDef] = field(default_factory=list)
    reference_count: int = 0


def _strip_sql_comments(sql: str) -> str:
    return re.sub(r"--.*?$", "", sql, flags=re.MULTILINE)


def _split_columns(body: str) -> list[str]:
    parts: list[str] = []
    current: list[str] = []
    depth = 0

    for char in body:
        if char == "(":
            depth += 1
        elif char == ")":
            depth -= 1

        if char == "," and depth == 0:
            part = "".join(current).strip()
            if part:
                parts.append(part)
            current = []
        else:
            current.append(char)

    part = "".join(current).strip()
    if part:
        parts.append(part)

    return parts


def parse_schema(path: Path) -> list[TableDef]:
    sql = _strip_sql_comments(path.read_text(encoding="utf-8"))
    tables: list[TableDef] = []

    pattern = re.compile(
        r"CREATE\s+TABLE\s+IF\s+NOT\s+EXISTS\s+([a-zA-Z_][\w]*)\s*\((.*?)\)\s*;",
        re.IGNORECASE | re.DOTALL,
    )

    for match in pattern.finditer(sql):
        table_name = match.group(1)
        body = match.group(2)
        table = TableDef(name=table_name)

        for part in _split_columns(body):
            clean = " ".join(part.split())
            if not clean:
                continue

            first_token = clean.split(" ", 1)[0].lower()
            if first_token in {"constraint", "primary", "foreign", "unique", "check"}:
                if " references " in f" {clean.lower()} ":
                    table.reference_count += 1
                continue

            pieces = clean.split()
            if len(pieces) < 2:
                continue

            column_name = pieces[0].strip('"')
            lower_clean = clean.lower()
            raw_type_tokens: list[str] = []
            for token in pieces[1:]:
                if token.lower() in {
                    "primary",
                    "not",
                    "null",
                    "references",
                    "default",
                    "unique",
                    "check",
                    "generated",
                    "constraint",
                    "collate",
                }:
                    break
                raw_type_tokens.append(token)

            table.columns.append(
                ColumnDef(
                    name=column_name,
                    raw_type=" ".join(raw_type_tokens),
                    not_null=(" not null" in f" {lower_clean} "),
                    references=(" references " in f" {lower_clean} "),
                )
            )

            if " references " in f" {lower_clean} ":
                table.reference_count += 1

        tables.append(table)

    return tables
