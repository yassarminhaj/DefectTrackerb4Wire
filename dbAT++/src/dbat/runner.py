from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path

from dbat.business_tests import run_business_tests
from dbat.config import load_config
from dbat.db import execute_sql_file, mask_db_url, recreate_database
from dbat.models import DbatRun
from dbat.report import write_reports
from dbat.schema_parser import parse_schema
from dbat.structural_tests import run_structural_tests


def run_dbat(
    *,
    project_name: str,
    schema_path: Path,
    seed_path: Path | None,
    stories_path: Path | None,
    config_path: Path | None,
    db_url: str,
    output_root: Path,
    recreate: bool,
) -> tuple[DbatRun, Path]:
    started_at = datetime.now(timezone.utc).replace(microsecond=0).isoformat()

    run = DbatRun(
        project_name=project_name,
        started_at=started_at,
        schema_path=schema_path,
        seed_path=seed_path,
        stories_path=stories_path,
        config_path=config_path,
        db_url_masked=mask_db_url(db_url),
    )

    if recreate:
        recreate_database(db_url)

    execute_sql_file(db_url, schema_path)
    if seed_path:
        execute_sql_file(db_url, seed_path)

    tables = parse_schema(schema_path)
    for result in run_structural_tests(db_url, tables):
        run.add(result)

    config = load_config(config_path)
    assertions = config.get("businessAssertions", [])
    for result in run_business_tests(db_url, assertions):
        run.add(result)

    report_dir = write_reports(run, output_root)
    return run, report_dir
