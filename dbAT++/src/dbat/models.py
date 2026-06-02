from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


@dataclass
class DbatResult:
    test_id: str
    name: str
    status: str
    category: str
    detail: str = ""
    expected: Any = None
    actual: Any = None

    @property
    def passed(self) -> bool:
        return self.status == "passed"


@dataclass
class DbatRun:
    project_name: str
    started_at: str
    schema_path: Path
    seed_path: Path | None
    stories_path: Path | None
    config_path: Path | None
    db_url_masked: str
    results: list[DbatResult] = field(default_factory=list)

    def add(self, result: DbatResult) -> None:
        self.results.append(result)

    @property
    def passed(self) -> int:
        return sum(1 for result in self.results if result.passed)

    @property
    def failed(self) -> int:
        return len(self.results) - self.passed
