from datetime import datetime
from uuid import uuid4

from .http_client import ApiClient
from .resolver import json_path, resolve_object, set_path


def build_initial_context(bundle) -> dict:
    run_id = datetime.now().strftime("%Y%m%d%H%M%S")
    context = {
        "global": {
            "runId": run_id,
            "environment": bundle.env,
            "project": bundle.project,
        },
        "secrets": dict(bundle.config.get("secrets", {})),
        "data": {},
    }
    for key, value in bundle.config.get("fixtureDefaults", {}).items():
        context[key] = value
    return context


def perform_login(client: ApiClient, bundle, context: dict) -> None:
    login = bundle.global_setup["login"]
    req = resolve_object(login["requestMessage"], context)
    response = client.send(req["method"], req["path"], req.get("headers"), req.get("query"), req.get("body"))
    if response.status_code >= 400:
        raise RuntimeError(f"Global login failed with status {response.status_code}: {response.body}")
    if response.status_code == 0:
        raise RuntimeError(f"Global login could not reach API: {response.body}")
    for name, path in login.get("capture", {}).items():
        set_path(context, f"global.{name}", json_path(response.body, path))


def resolve_test_data(client: ApiClient, bundle, context: dict) -> None:
    context["data"] = {}
    _resolve_api_collection(client, context, "projects", "/api/v1/projects", bundle.test_data_catalog.get("projects", {}), "projectName")
    _resolve_api_collection(client, context, "environments", "/api/v1/environments", bundle.test_data_catalog.get("environments", {}), "environmentName")
    _resolve_api_collection(client, context, "users", "/api/v1/users", bundle.test_data_catalog.get("users", {}), "username")
    _resolve_releases(client, context, bundle.test_data_catalog.get("releases", {}))
    context["data"]["severities"] = _static_lookup(bundle.config, "severities", bundle.test_data_catalog.get("severities", {}))
    context["data"]["priorities"] = _static_lookup(bundle.config, "priorities", bundle.test_data_catalog.get("priorities", {}))
    context["data"]["workflowStatuses"] = {
        name: {"value": item["value"]} for name, item in bundle.test_data_catalog.get("workflowStatuses", {}).items()
    }


def prepare_common_fixtures(client: ApiClient, bundle, context: dict) -> None:
    if not bundle.config.get("prepareCommonFixtures", False):
        return
    headers = {"Authorization": f"Bearer {context['global']['accessToken']}"}
    run_id = context["global"]["runId"]

    if "createdUserId" not in context:
        user = client.send("POST", "/api/v1/users", headers, {}, {
            "name": f"Fixture User {run_id}",
            "email": f"fixture.user.{run_id}@example.com",
            "username": f"fixture.user.{run_id}",
            "password": "Welcome123",
            "confirmPassword": "Welcome123",
            "isActive": True,
            "defaultDataContext": "Test",
        })
        if user.status_code == 201:
            context["createdUserId"] = user.body["id"]

    if "createdProjectId" not in context:
        project = client.send("POST", "/api/v1/projects", headers, {}, {
            "projectName": f"Fixture Project {run_id}",
            "description": "Created by apiAT++ common fixture.",
            "isActive": True,
        })
        if project.status_code == 201:
            context["createdProjectId"] = project.body["id"]

    if "createdEnvironmentId" not in context:
        env = client.send("POST", "/api/v1/environments", headers, {}, {
            "environmentName": f"QA-FIXTURE-{run_id}",
            "description": "Created by apiAT++ common fixture.",
            "isActive": True,
            "sortOrder": 99,
        })
        if env.status_code == 201:
            context["createdEnvironmentId"] = env.body["id"]

    if "createdReleaseId" not in context:
        rel = client.send("POST", "/api/v1/releases", headers, {}, {
            "projectId": context["data"]["projects"]["billingCore"]["id"],
            "releaseVersion": f"FIXTURE-{run_id}",
            "plannedDeploymentDate": "2026-05-30",
            "actualDeploymentDate": None,
            "isActive": True,
        })
        if rel.status_code == 201:
            context["createdReleaseId"] = rel.body["id"]

    if "createdDefectId" not in context:
        defect = client.send("POST", "/api/v1/defects", headers, {"forceCreate": "true"}, {
            "title": f"Fixture defect {run_id}",
            "description": "Created by apiAT++ common fixture.",
            "projectId": context["data"]["projects"]["billingCore"]["id"],
            "moduleComponent": "Fixture Module",
            "environmentId": context["data"]["environments"]["uat"]["id"],
            "severityId": context["data"]["severities"]["high"]["id"],
            "priorityId": context["data"]["priorities"]["p1"]["id"],
            "assignedToUserId": context["data"]["users"]["aishaKhan"]["id"],
            "stepsHtml": "<p>Fixture steps.</p>",
            "expectedResult": "Fixture expected result.",
            "actualResult": "Fixture actual result.",
        })
        if defect.status_code == 201:
            context["createdDefectId"] = defect.body["id"]

    defect_id = context.get("createdDefectId")
    if defect_id and "createdAttachmentId" not in context:
        attachment = client.send("POST", f"/api/v1/defects/{defect_id}/attachments", headers, {}, {
            "filename": f"fixture-{run_id}.png",
            "contentType": "image/png",
            "fileSizeBytes": 12345,
        })
        if attachment.status_code == 201:
            context["createdAttachmentId"] = attachment.body["id"]

    if defect_id and "createdCommentId" not in context:
        comment = client.send("POST", f"/api/v1/defects/{defect_id}/comments", headers, {}, {
            "commentText": f"Fixture comment {run_id}",
        })
        if comment.status_code == 201:
            context["createdCommentId"] = comment.body["id"]

    if defect_id and "createdInlineAssetId" not in context:
        asset = client.send("POST", f"/api/v1/defects/{defect_id}/inline-assets", headers, {}, {
            "filename": f"fixture-inline-{run_id}.png",
            "contentType": "image/png",
            "fileSizeBytes": 12345,
            "widthPx": 800,
            "heightPx": 600,
        })
        if asset.status_code == 201:
            context["createdInlineAssetId"] = asset.body["id"]


def _resolve_api_collection(client: ApiClient, context: dict, name: str, path: str, catalog: dict, name_field: str) -> None:
    headers = {"Authorization": f"Bearer {context['global']['accessToken']}"}
    response = client.send("GET", path, headers, {}, None)
    items = response.body.get("items", []) if isinstance(response.body, dict) else []
    context["data"][name] = {}
    for alias, cfg in catalog.items():
        selector = cfg.get("selector", {})
        found = _find_match(items, selector)
        if found is None:
            raise RuntimeError(f"Could not resolve test data {name}.{alias} using selector {selector}")
        context["data"][name][alias] = found


def _resolve_releases(client: ApiClient, context: dict, catalog: dict) -> None:
    headers = {"Authorization": f"Bearer {context['global']['accessToken']}"}
    context["data"]["releases"] = {}
    for alias, cfg in catalog.items():
        selector = dict(cfg.get("selector", {}))
        project_alias = selector.pop("project", None)
        query = {}
        if project_alias:
            query["projectId"] = context["data"]["projects"][project_alias]["id"]
        response = client.send("GET", "/api/v1/releases", headers, query, None)
        items = response.body.get("items", []) if isinstance(response.body, dict) else []
        found = _find_match(items, selector)
        if found:
            context["data"]["releases"][alias] = found


def _static_lookup(config: dict, group: str, catalog: dict) -> dict:
    configured = config.get("staticData", {}).get(group, {})
    resolved = {}
    for alias, cfg in catalog.items():
        selector_name = (cfg.get("selector", {}).get("name") or "").lower()
        for key, item in configured.items():
            if key.lower() == alias.lower() or item.get("name", "").lower() == selector_name:
                resolved[alias] = item
                break
        if alias not in resolved:
            raise RuntimeError(f"Could not resolve static data {group}.{alias}")
    return resolved


def _find_match(items: list[dict], selector: dict) -> dict | None:
    for item in items:
        if all(_matches(item, key, expected) for key, expected in selector.items()):
            return item
    return None


def _matches(item: dict, key: str, expected) -> bool:
    actual = item.get(key)
    return str(actual).lower() == str(expected).lower() if isinstance(expected, str) else actual == expected
