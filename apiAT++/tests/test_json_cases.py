import os

import pytest

from api_at_plus.loader import iter_cases, load_project, validate_bundle
from api_at_plus.runner import run_bundle


def pytest_generate_tests(metafunc):
    if "case_id" in metafunc.fixturenames:
        project = os.getenv("APIAT_PROJECT", "defect-tracker")
        env = os.getenv("APIAT_ENV", "local")
        bundle = load_project(project, env)
        cases = [(module, case["caseId"]) for module, case in iter_cases(bundle)]
        metafunc.parametrize("module,case_id", cases, ids=[case_id for _, case_id in cases])


def test_catalog_valid():
    bundle = load_project(os.getenv("APIAT_PROJECT", "defect-tracker"), os.getenv("APIAT_ENV", "local"))
    assert validate_bundle(bundle) == []


@pytest.mark.apiat
def test_api_case(module, case_id):
    bundle = load_project(os.getenv("APIAT_PROJECT", "defect-tracker"), os.getenv("APIAT_ENV", "local"))
    result = run_bundle(bundle, module=module, case_id=case_id)
    assert result["summary"]["failed"] == 0
