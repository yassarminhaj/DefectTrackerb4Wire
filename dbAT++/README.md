# dbAT++

dbAT++ is a reusable database acceptance testing framework.

Product name: **dbAT++**  
Filesystem/package name: `dbATpp` / `dbat`

## v0.1 Scope

dbAT++ v0.1 focuses on repeatable PostgreSQL database checks:

- create/recreate a dedicated test database
- run `schema.sql`
- optionally run `seed.sql`
- inspect PostgreSQL catalog
- run generated structural checks
- run project-specific business assertions from JSON config
- publish JSON and Markdown reports

It does not yet use AI to generate business cases from user stories. The intended v0.2 direction is:

```text
schema.sql + seed.sql + user_stories.md
        -> dbAT++ analyzer
        -> generated dbat.config.json
        -> executable DB acceptance test suite
```

## Run Against Defect Tracker

From this folder:

```powershell
.\run_defect_tracker.ps1
```

Or run the framework directly:

```powershell
$env:PYTHONPATH = "src"
..\defect-tracker\.venv\Scripts\python.exe -m dbat run `
  --project-name DefectTracker `
  --schema ..\defect-tracker\database\schema.sql `
  --seed ..\defect-tracker\database\seed.sql `
  --stories ..\defect-tracker\database\user_stories.md `
  --config ..\defect-tracker\database\dbat.config.json `
  --db-url postgresql://postgres:postgres123@localhost:5432/defect_tracker_dbat `
  --recreate-database
```

Reports are written to:

```text
reports/<ProjectName>_<timestamp>/
```

Latest verified run:

```text
DefectTracker: 275 passed, 0 failed
```

## Config Format

Business assertions are project-specific SQL checks:

```json
{
  "businessAssertions": [
    {
      "id": "DBAT-BIZ-001",
      "name": "InProgress allows Fixed and Rejected",
      "sql": "select count(*) = 2 from workflow_transitions where from_status = 'InProgress' and to_status in ('Fixed', 'Rejected')",
      "expected": true
    }
  ]
}
```

Supported assertion styles:

- `expected`: compares the first selected value
- `minRows`: requires at least this many returned rows
- `maxRows`: requires no more than this many returned rows
- `exactRows`: requires exactly this many returned rows

## Design Boundary

dbAT++ validates the database foundation. API behavior, UI behavior, and service-layer validation should remain in API/UI test layers.
