import json
from datetime import datetime, timezone
from pathlib import Path


def write_results(bundle, payload: dict) -> Path:
    results_dir = bundle.root / "projects" / bundle.project / "results"
    results_dir.mkdir(parents=True, exist_ok=True)
    run_id = payload["runId"]
    path = results_dir / f"{run_id}.results.json"
    with path.open("w", encoding="utf-8") as handle:
        json.dump(payload, handle, indent=2, default=str)
    return path


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()
