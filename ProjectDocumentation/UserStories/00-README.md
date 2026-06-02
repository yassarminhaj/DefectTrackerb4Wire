# Defect Tracker — User Stories

Generated from the screen-recording demos in this folder. One markdown file per feature folder. Each story includes a user-story statement, comprehensive acceptance criteria, workflow / interaction flow, validation rules, error handling and edge cases, plus UI / UX notes — ready to paste into Jira, Linear, GitHub Issues, or Azure DevOps as individual tickets.

## Index

| # | File | Source folder | # of stories |
|---|---|---|---|
| 1 | [01-Login-and-Authentication.md](./01-Login-and-Authentication.md) | LoginFeature | 3 |
| 2 | [02-Dashboard.md](./02-Dashboard.md) | DashboardFunctionality | 5 |
| 3 | [03-Defect-Management.md](./03-Defect-Management.md) | Defect Functionality | 6 |
| 4 | [04-Parameters-Management.md](./04-Parameters-Management.md) | ParamFeatures | 4 |
| 5 | [05-Status-Workflow.md](./05-Status-Workflow.md) | StatusWorflow | 3 |

**Total:** 21 stories across 5 features.

## Story ID prefixes
- `US-LOGIN-***` — Login & Authentication
- `US-DASH-***` — Dashboard
- `US-DEF-***` — Defect Management
- `US-PARAM-***` — Parameters (Projects / Users / Environments)
- `US-WF-***` — Status Workflow

## Application overview (gathered from the demos)
- **Product:** Defect Tracker — QA Defect Lifecycle Management Tool
- **Vendor footer:** Solution By © Improve Software Labs
- **Tech stack hints (from the URL bar):** Static demo site at `Y:/SoftwareProjects/FlaskProjects/DefectTracking/Tool_SourceCode/static_site/static-ui/` — likely a Flask backend serving HTML/JS pages.
- **Key entities:** Defect, Project, Environment, User, Status (workflow node), Comment, Attachment, Release Version.
- **Cross-cutting concept:** "Data Context" (Test / Prod / All) — a session-wide environment-family filter set at login and switchable from the profile menu.

## How to import these into your tracker

### Jira
1. Open any of the feature .md files.
2. Copy each `## US-XXX-NNN` section.
3. In Jira, create a new Story; paste the title (everything after the `—`) into Summary; paste Description + AC + Workflow + Validation Rules + Edge Cases into Description (Jira's wiki markup or markdown editor handles this well).

### Linear
1. Use Linear's bulk-import-from-markdown or paste each section into a new issue.
2. Use the file headers to set Project / Module labels.

### GitHub Projects
1. Create one Issue per `## US-XXX-NNN` section.
2. Use the heading text after the `—` as the Issue title.
3. Use the section body as the Issue description.
4. Optional: tag with the feature label (e.g. `feature:dashboard`).

## Provenance / how this was produced
- Source: 8 screen-recording videos (~22 minutes, 1.0 GB) located in the sibling feature folders.
- Each video was sampled at 1 frame / 8 seconds (153 frames total) and OCR'd with Tesseract to capture every UI element, label, button, and data row.
- Stories were synthesised by reading the OCR'd UI text together with strategic visual review of key frames (forms, modals, the workflow editor canvas).
- Audio narration could not be transcribed offline (Whisper model downloads were blocked by the sandbox). The stories reflect everything visible on screen — please supplement any narration-only nuances directly when reviewing.

If anything looks off vs. what you intended to demonstrate in the videos, flag it and I'll iterate.
