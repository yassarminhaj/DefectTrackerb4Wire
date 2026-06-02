# apiAT++

apiAT++ is a generic JSON-driven API automation framework. It is intentionally decoupled from any single backend project: a project contributes test-case JSON files, and apiAT++ handles execution, assertions, and machine-readable result output.

## Quick Start

Start the API you want to test first. For the Defect Tracker local project:

```powershell
cd Y:\SoftwareProjects\FlaskProjects\DefectTracking\Tool_SourceCode\defect-tracker
.\.venv\Scripts\python.exe app.py
```

Then open another PowerShell window and go to apiAT++:

```powershell
cd Y:\SoftwareProjects\FlaskProjects\DefectTracking\Tool_SourceCode\apiAT++
```

Validate the test catalog:

```powershell
python -m src.api_at_plus validate --project defect-tracker --env local
```

List all cases:

```powershell
python -m src.api_at_plus list --project defect-tracker --env local
```

Run all cases:

```powershell
python -m src.api_at_plus run --project defect-tracker --env local
```

Run a single module:

```powershell
python -m src.api_at_plus run --project defect-tracker --env local --module defects
```

Run a single case:

```powershell
python -m src.api_at_plus run --project defect-tracker --env local --case DEFECT-API-001
```

Validate case files without calling APIs:

```powershell
python -m src.api_at_plus validate --project defect-tracker
```

Generate an HTML report from the latest result:

```powershell
python -m src.api_at_plus report --project defect-tracker --env local
```

Generate an HTML report from a specific result file:

```powershell
python -m src.api_at_plus report --project defect-tracker --env local --result-file "Y:\SoftwareProjects\FlaskProjects\DefectTracking\Tool_SourceCode\apiAT++\projects\defect-tracker\results\RUN-20260524092707.results.json"
```

If you are already inside the `apiAT++` folder, you can also pass only the result filename:

```powershell
python -m src.api_at_plus report --project defect-tracker --env local --result-file "RUN-20260524092707.results.json"
```

Or pass only the run id:

```powershell
python -m src.api_at_plus report --project defect-tracker --env local --result-file "RUN-20260524092707"
```

Reports are written to:

```text
projects\<project-name>\reports
```

Each report file is timestamped so regenerating a report never overwrites an earlier HTML artifact.

## Structure

- `projects/<project-name>/test-cases`: JSON test catalog for that project.
- `projects/<project-name>/test-data`: reusable runtime setup and semantic data selectors for that project.
- `projects/<project-name>/config`: environment config and secrets placeholders.
- `projects/<project-name>/results`: JSON execution outputs.
- `projects/<project-name>/reports`: future HTML/report outputs.
- `src/api_at_plus`: framework runtime.
- `schemas`: JSON schema contracts for test-case files.
- `tests`: pytest bridge for CI-style execution.

Execution results are separate from test definitions by design. Test definitions stay stable; each run creates a new result JSON artifact.

## Test Data Layout

`test-cases` contains only executable case catalogs such as `defects.testcases.json`.

`test-data` contains reusable data definitions:

- `global.setup.json`: login/bootstrap behavior and runtime captures such as access tokens.
- `test-data.catalog.json`: semantic selectors such as `billingCore`, `uat`, `aishaKhan`, and workflow status names.

This separation keeps business test cases readable while allowing the framework to resolve concrete IDs per environment at run time.

## Test Case Contract

Each case is written for both humans and the automation engine:

- `caseId`: stable unique identifier used for counting, filtering, and test-management mapping.
- `title`: short purpose statement.
- `description`: human-readable explanation of what the case confirms.
- `severity`: business/testing importance.
- `testType`: one of `smoke`, `contract`, `negative`, `security`, `business-rule`, or `integration`.
- `precondition`: readable setup assumptions.
- `requestMessage`: executable HTTP method, path, headers, query, and body.
- `expectedResponse`: expected status code plus executable checks.
- `dbExpectation`: human-readable database expectations for later DB assertion expansion.

`contract` covers both response-shape verification and request permutations, including mandatory-only requests, optional-field requests, and response element presence checks.

## Executable Assertions

Checks must be assertion objects. Plain text checks are intentionally not supported for pass/fail decisions, so reports do not produce `passed_with_manual_checks`.

Supported check types:

- `exists`
- `notExists`
- `equals`
- `notEquals`
- `contains`
- `in`
- `type`
- `isNull`
- `isNotNull`
- `arrayMinLength`
- `arrayLength`
- `allItemsEqual`
- `allItemsContain`
- `existsAll`
- `emptyBody`

Expected values can reference the resolved request context using `$context`, for example:

```json
{
  "type": "equals",
  "label": "Response email matches request value.",
  "path": "$.email",
  "expected": "$context.request.body.email"
}
```

## Current Defect Tracker Baseline

The current `defect-tracker` catalog contains 121 executable cases across auth, users, projects, environments, releases, workflow, defects, attachments, inline assets, comments, history, and dashboard modules.

Latest verified local baseline:

```text
Total: 121
Passed: 121
Failed: 0
Manual checks: 0
```

Latest generated report:

```text
Y:\SoftwareProjects\FlaskProjects\DefectTracking\Tool_SourceCode\apiAT++\projects\defect-tracker\reports\RUN-20260524164920.20260524165059.report.html
```
