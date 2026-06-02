from __future__ import annotations

import argparse
import sys
from pathlib import Path

from dbat.runner import run_dbat


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="dbat", description="dbAT++ database acceptance testing.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    run_parser = subparsers.add_parser("run", help="Run database acceptance tests.")
    run_parser.add_argument("--project-name", required=True)
    run_parser.add_argument("--schema", required=True, type=Path)
    run_parser.add_argument("--seed", type=Path)
    run_parser.add_argument("--stories", type=Path)
    run_parser.add_argument("--config", type=Path)
    run_parser.add_argument("--db-url", required=True)
    run_parser.add_argument("--output", type=Path, default=Path("reports"))
    run_parser.add_argument("--recreate-database", action="store_true")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "run":
        run, report_dir = run_dbat(
            project_name=args.project_name,
            schema_path=args.schema.resolve(),
            seed_path=args.seed.resolve() if args.seed else None,
            stories_path=args.stories.resolve() if args.stories else None,
            config_path=args.config.resolve() if args.config else None,
            db_url=args.db_url,
            output_root=args.output.resolve(),
            recreate=args.recreate_database,
        )

        print(f"dbAT++ report: {report_dir}")
        print(f"Total: {len(run.results)} | Passed: {run.passed} | Failed: {run.failed}")

        if run.failed:
            for result in run.results:
                if not result.passed:
                    print(f"FAIL {result.test_id}: {result.name} expected={result.expected} actual={result.actual}")
                    if result.detail:
                        print(f"  {result.detail}")
            return 1

        return 0

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
