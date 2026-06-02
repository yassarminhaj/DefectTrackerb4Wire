import argparse
import json
import sys
from pathlib import Path

from .loader import load_project, validate_bundle
from .report_builder import build_html_report
from .runner import run_bundle


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="apiAT++", description="Generic JSON-driven API automation framework.")
    sub = parser.add_subparsers(dest="command", required=True)

    run = sub.add_parser("run", help="Execute API test cases.")
    run.add_argument("--project", default="defect-tracker")
    run.add_argument("--env", default="local")
    run.add_argument("--module")
    run.add_argument("--case")
    run.add_argument("--dry-run", action="store_true")

    validate = sub.add_parser("validate", help="Validate project test case JSON.")
    validate.add_argument("--project", default="defect-tracker")
    validate.add_argument("--env", default="local")

    list_cmd = sub.add_parser("list", help="List loaded test cases.")
    list_cmd.add_argument("--project", default="defect-tracker")
    list_cmd.add_argument("--env", default="local")
    list_cmd.add_argument("--module")

    report = sub.add_parser("report", help="Generate an HTML report from a result JSON file.")
    report.add_argument("--project", default="defect-tracker")
    report.add_argument("--env", default="local")
    report.add_argument("--result-file", help="Optional path to a .results.json file. Defaults to latest project result.")

    args = parser.parse_args(argv)
    bundle = load_project(args.project, args.env)

    if args.command == "validate":
        errors = validate_bundle(bundle)
        if errors:
            print(json.dumps({"valid": False, "errors": errors}, indent=2))
            return 1
        print(json.dumps({"valid": True, "message": "Test case catalog is valid."}, indent=2))
        return 0

    if args.command == "list":
        from .loader import iter_cases

        cases = [{"module": module, "caseId": case["caseId"], "title": case["title"]} for module, case in iter_cases(bundle, args.module)]
        print(json.dumps({"count": len(cases), "cases": cases}, indent=2))
        return 0

    if args.command == "run":
        try:
            result = run_bundle(bundle, args.module, args.case, args.dry_run)
        except RuntimeError as exc:
            print(json.dumps({"summary": {"failed": 1}, "error": str(exc)}, indent=2))
            return 1
        print(json.dumps({"summary": result["summary"], "resultFile": result.get("resultFile")}, indent=2))
        return 1 if result["summary"]["failed"] else 0

    if args.command == "report":
        result_file = Path(args.result_file) if args.result_file else None
        try:
            output = build_html_report(bundle, result_file)
        except FileNotFoundError as exc:
            print(json.dumps({"error": str(exc)}, indent=2))
            return 1
        print(json.dumps({"reportFile": str(output)}, indent=2))
        return 0

    return 1


if __name__ == "__main__":
    sys.exit(main())
