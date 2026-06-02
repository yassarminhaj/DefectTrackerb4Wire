import json
from dataclasses import dataclass
from pathlib import Path


@dataclass
class ProjectBundle:
    root: Path
    project: str
    env: str
    config: dict
    global_setup: dict
    test_data_catalog: dict
    suites: list[dict]


REQUIRED_CASE_FIELDS = {
    "caseId",
    "title",
    "description",
    "severity",
    "testType",
    "precondition",
    "requestMessage",
    "expectedResponse",
}


def read_json(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def framework_root() -> Path:
    return Path(__file__).resolve().parents[2]


def load_project(project: str, env: str, root: Path | None = None) -> ProjectBundle:
    root = root or framework_root()
    project_root = root / "projects" / project
    case_dir = project_root / "test-cases"
    data_dir = project_root / "test-data"
    config_path = project_root / "config" / f"{env}.json"
    if not project_root.exists():
        raise FileNotFoundError(f"Project folder not found: {project_root}")
    if not config_path.exists():
        raise FileNotFoundError(f"Environment config not found: {config_path}")
    if not case_dir.exists():
        raise FileNotFoundError(f"Test case folder not found: {case_dir}")
    global_setup_path = _first_existing(data_dir / "global.setup.json", case_dir / "global.setup.json")
    test_data_path = _first_existing(data_dir / "test-data.catalog.json", case_dir / "test-data.catalog.json")

    suites = []
    for path in sorted(case_dir.rglob("*.testcases.json")):
        suites.append(read_json(path))

    return ProjectBundle(
        root=root,
        project=project,
        env=env,
        config=read_json(config_path),
        global_setup=read_json(global_setup_path),
        test_data_catalog=read_json(test_data_path),
        suites=suites,
    )


def _first_existing(*paths: Path) -> Path:
    for path in paths:
        if path.exists():
            return path
    joined = ", ".join(str(path) for path in paths)
    raise FileNotFoundError(f"Required file not found. Checked: {joined}")


def iter_cases(bundle: ProjectBundle, module: str | None = None, case_id: str | None = None):
    for suite in bundle.suites:
        suite_module = suite.get("module", "")
        if module and suite_module.lower() != module.lower():
            continue
        for case in suite.get("testCases", []):
            if case_id and case.get("caseId") != case_id:
                continue
            yield suite_module, case


def validate_bundle(bundle: ProjectBundle) -> list[str]:
    errors: list[str] = []
    seen: set[str] = set()
    if "login" not in bundle.global_setup:
        errors.append("global.setup.json is missing login definition.")
    for suite_module, case in iter_cases(bundle):
        case_id = case.get("caseId")
        if not case_id:
            errors.append(f"{suite_module}: case is missing caseId.")
            continue
        if case_id in seen:
            errors.append(f"Duplicate caseId found: {case_id}")
        seen.add(case_id)
        missing = sorted(REQUIRED_CASE_FIELDS - set(case.keys()))
        if missing:
            errors.append(f"{case_id}: missing fields {', '.join(missing)}")
        req = case.get("requestMessage", {})
        for field in ["method", "path", "headers", "query", "body"]:
            if field not in req:
                errors.append(f"{case_id}: requestMessage missing {field}")
        if "statusCode" not in case.get("expectedResponse", {}):
            errors.append(f"{case_id}: expectedResponse missing statusCode")
    return errors
