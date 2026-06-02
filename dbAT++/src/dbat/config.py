from __future__ import annotations

import json
from pathlib import Path
from typing import Any


def load_config(path: Path | None) -> dict[str, Any]:
    if path is None:
        return {"businessAssertions": []}

    return json.loads(path.read_text(encoding="utf-8"))
