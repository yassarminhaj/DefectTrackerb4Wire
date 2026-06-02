from .assertion_engine import evaluate_expected
from .data_context import build_initial_context, perform_login, prepare_common_fixtures, resolve_test_data
from .http_client import ApiClient
from .loader import iter_cases
from .resolver import resolve_object
from .result_writer import utc_now, write_results


def run_bundle(bundle, module: str | None = None, case_id: str | None = None, dry_run: bool = False) -> dict:
    context = build_initial_context(bundle)
    client = ApiClient(bundle.config["baseUrl"])
    started = utc_now()
    if not dry_run:
        perform_login(client, bundle, context)
        resolve_test_data(client, bundle, context)
        if not (module and module.lower() == "auth"):
            prepare_common_fixtures(client, bundle, context)

    results = []
    for suite_module, case in iter_cases(bundle, module, case_id):
        results.append(run_case(client, context, suite_module, case, dry_run))

    summary = summarize(results)
    payload = {
        "runId": f"RUN-{context['global']['runId']}",
        "project": bundle.project,
        "environment": bundle.env,
        "startedAt": started,
        "finishedAt": utc_now(),
        "summary": summary,
        "results": results,
    }
    if not dry_run:
        payload["resultFile"] = str(write_results(bundle, payload))
    return payload


def run_case(client: ApiClient, context: dict, module: str, case: dict, dry_run: bool = False) -> dict:
    base = {
        "caseId": case.get("caseId"),
        "module": module,
        "title": case.get("title"),
        "description": case.get("description"),
        "severity": case.get("severity"),
        "testType": case.get("testType"),
        "precondition": case.get("precondition", []),
        "dbExpectation": case.get("dbExpectation", []),
    }
    if dry_run:
        return {**base, "result": "dry_run", "requestMessage": case["requestMessage"], "checks": []}

    try:
        request_message = resolve_object(case["requestMessage"], context)
    except Exception as exc:
        return {**base, "result": "failed", "failureReason": f"Variable resolution failed: {exc}", "checks": []}

    response = client.send(
        request_message["method"],
        request_message["path"],
        request_message.get("headers"),
        request_message.get("query"),
        request_message.get("body"),
    )
    assertion_context = {
        "request": request_message,
        "global": context.get("global", {}),
        "data": context.get("data", {}),
    }
    result, checks = evaluate_expected(case, response, assertion_context)
    _capture_common_ids(context, case.get("caseId", ""), response.body)
    return {
        **base,
        "requestMessage": _sanitize(request_message),
        "expectedResponse": case.get("expectedResponse"),
        "actualResponse": {
            "statusCode": response.status_code,
            "body": _sanitize(response.body),
            "elapsedMs": response.elapsed_ms,
        },
        "result": result,
        "failureReason": "; ".join(c.message for c in checks if c.status == "failed") or None,
        "checks": [c.__dict__ for c in checks],
    }


def summarize(results: list[dict]) -> dict:
    summary = {"total": len(results), "passed": 0, "passedWithManualChecks": 0, "failed": 0, "dryRun": 0}
    for item in results:
        result = item.get("result")
        if result == "passed":
            summary["passed"] += 1
        elif result == "passed_with_manual_checks":
            summary["passedWithManualChecks"] += 1
        elif result == "dry_run":
            summary["dryRun"] += 1
        else:
            summary["failed"] += 1
    return summary


def _capture_common_ids(context: dict, case_id: str, body):
    if not isinstance(body, dict) or "id" not in body:
        return
    prefix_map = {
        "USERS-API-004": "createdUserId",
        "PROJECTS-API-004": "createdProjectId",
        "ENV-API-006": "createdEnvironmentId",
        "RELEASES-API-003": "createdReleaseId",
        "DEFECT-API-005": "createdDefectId",
        "ATTACH-API-002": "createdAttachmentId",
        "COMMENT-API-002": "createdCommentId",
        "INLINE-API-001": "createdInlineAssetId",
    }
    if case_id in prefix_map:
        context[prefix_map[case_id]] = body["id"]


def _sanitize(value):
    if isinstance(value, list):
        return [_sanitize(v) for v in value]
    if isinstance(value, dict):
        out = {}
        for key, item in value.items():
            if key.lower() in {"authorization", "accesstoken", "refreshtoken", "password", "confirmpassword", "previouspassword", "newpassword"}:
                out[key] = "***"
            else:
                out[key] = _sanitize(item)
        return out
    return value
