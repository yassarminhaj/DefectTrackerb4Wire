$ErrorActionPreference = "Stop"

$env:PYTHONPATH = "src"

..\defect-tracker\.venv\Scripts\python.exe -m dbat run `
  --project-name DefectTracker `
  --schema ..\defect-tracker\database\schema.sql `
  --seed ..\defect-tracker\database\seed.sql `
  --stories ..\defect-tracker\database\user_stories.md `
  --config ..\defect-tracker\database\dbat.config.json `
  --db-url postgresql://postgres:postgres123@localhost:5432/defect_tracker_dbat `
  --recreate-database
