# Feature: Defect Management

**Application:** Defect Tracker — QA Defect Lifecycle Management Tool
**Source videos:** `Defect Functionality/2026-05-09 17-33-51.mp4`, `Defect Functionality/2026-05-09 17-45-41.mp4`
**Screens covered:** `defect_list.html`, `defect_detail.html`, `defect_edit.html`, `defect_create.html`

The Defect Management feature is the operational core of the application. It allows users to list, filter, sort, create, view, edit, and collaborate on defects through their full lifecycle.

---

## US-DEF-001 — List defects with filters

**As a** QA member
**I want to** see all defects in a single list with rich filtering and sorting
**So that** I can quickly find the defects I need to triage, work on, or report on.

### Description
The Defects screen (`defect_list.html`) opens with a top header `Defects`, a primary `Create Defect` button (top-right, red filled), a Defect Filters strip, and a Defect Records table.

### Acceptance Criteria
1. Header: `Defects` title and a `Create Defect` action top-right (red button, opens `defect_create.html`).
2. **Defect Filters** panel (collapsed by default) shows `Expand | Clear Filters | Export CSV`.
3. When expanded, filters are arranged in two rows:
   - Row 1: `Search` (placeholder "ID, title, assignee"), `Project`, `Environment`, `Status`.
   - Row 2: `Severity`, `Priority`, `Assigned To`, `Release Version`.
   - An `Apply Filters` button (dark, right-aligned) commits the filter set.
4. **Clear Filters** resets every input.
5. **Export CSV** downloads the currently filtered records.
6. **Defect Records** table columns (with sort indicators on each header arrow):
   - `Defect ID` (link with edit-pen icon), `Title`, `Project`, `Environment`, `Severity` (pill), `Priority`, `Status` (pill), `Assigned To`, `Release Version`, `Created By`, `Created Date` (visible on horizontal scroll).
7. Counter above the table: `Showing 1-N of M records` (or `Showing 1-N of M filtered records`).
8. Pagination: 10 rows per page; footer shows `Previous | Page X of Y | Next`.
9. Clicking the Defect ID (or anywhere on the row) navigates to `defect_detail.html?id=<DefectID>&back=defect_list.html`.
10. Each column header is sortable — clicking toggles ascending / descending; the arrow icon flips. (Demonstrated in video: sorting by Created Date.)

### Validation / Edge Cases
- Filtering by Severity = `High` AND Environment = `SIT` returns only matches (verified: filtered to 1 record `DF-1054 Payment retry creates duplicate transaction note`).
- Filtering by Project alone (e.g. Claims Portal) returns 4 records — verifies project filter cardinality.
- Filter combinations apply with AND across categories.
- Empty result → `No defects match your filters.` with `Clear Filters` shortcut.
- Search must match Defect ID exact, or substring of Title or assignee name.
- The list must respect the active **Data Context** (Test/Prod/All) inherited from the session.

---

## US-DEF-002 — View defect detail

**As a** QA member or developer
**I want to** open a defect and see all the information about it on one page
**So that** I have full context to act, comment, or update.

### Description
The Defect Detail page (`defect_detail.html`) has the following structure (top-to-bottom):
1. **Page header bar** — `Defect Detail` title (left), `Back to Defects` link (right).
2. **Summary card** — `DF-<ID> | <Project> | <Environment> | Assigned to <Name> | Created by <user>` plus three coloured status pills (Status / Severity / Priority). Beneath that, the defect title in large bold.
3. **Defect Information** section with four tab labels (right-aligned): `General` (default), `Execution Details`, `Attachments`, `Release`.
4. **Collaboration & Audit** section with two tabs: `Comments` (default), `History`.

### Acceptance Criteria
1. Summary card pills must reflect current values:
   - Status (e.g. `In Progress` — green).
   - Severity (e.g. `High Severity` — red).
   - Priority (e.g. `P1 Priority` — red).
2. **General** tab content (read-only fields):
   - Two-column layout: Defect ID, Project, Environment, Module, Assigned To, Created By.
   - Description (long-text, full width below the grid).
3. **Execution Details** tab:
   - `Steps to Replicate` (numbered list).
   - `Expected Result` (free text).
   - `Actual Result` (free text).
4. **Attachments** tab:
   - Table with columns `File`, `Type`, `Actions` (`Download` and `Preview` buttons per file).
   - File types observed: `Image` (png/jpg), `Log`, `JSON`. Allowed types: `png, jpg, jpeg, pdf, doc, docx, txt, log, json`.
   - **Add supporting files** drop zone below the list with the allowed-types caption.
5. **Release** tab — release-related metadata for the defect (release version, planned-fix release, deployment date).
6. **Collaboration & Audit / Comments** tab:
   - Lists each comment with author name, body, and timestamp `YYYY-MM-DD HH:mm`.
   - Shows an input box at the bottom for adding a new comment (US-DEF-005).
7. **Collaboration & Audit / History** tab — chronological audit log of every status/field change.
8. **Back to Defects** returns the user to whichever list they came from (uses the `back=` URL param).

### Validation / Edge Cases
- If no attachments exist → table shows `No attachments yet.` and the drop zone remains.
- If user has read-only role, edit affordances are hidden but Download/Preview still work.
- Long descriptions and comments must wrap; do not truncate without a "show more" affordance.

---

## US-DEF-003 — Edit a defect

**As a** QA member or assigned developer
**I want to** edit a defect's information
**So that** I can update its status, reassign it, fix metadata, and record progress.

### Description
The Edit Defect page (`defect_edit.html?id=<DefectID>`) is reached from a defect's edit pen (in the list) or the Edit action on the detail page. It mirrors the detail layout but the fields become editable.

### Acceptance Criteria
1. Same summary card and tabbed layout as Defect Detail. Status/Severity/Priority pills update live as fields change.
2. **General** tab — editable fields:
   - `Defect ID` — read-only (auto-generated, e.g. `DF-1042`).
   - `Project` — dropdown of active projects (Claims Portal, Billing Core, Mobile QA, Legacy CRM…).
   - `Environment` — dropdown (DEV, SIT, UAT, Pre-Prod, PROD).
   - `Module` — free text or autocomplete (e.g. "Invoice Review").
   - `Status` — dropdown driven by **Status Workflow**: only transitions allowed by the workflow appear (see US-WF-001). Observed values in the dropdown: `In Progress`, `Fixed`, `Developer Rejected`, `Assigned Again`, etc.
   - `Assigned To` — dropdown of active users.
   - `Created By` — read-only (e.g. `qa.user`).
   - `Description` — multi-line textarea.
3. **Execution Details** tab — editable `Steps to Replicate`, `Expected Result`, `Actual Result`.
4. **Attachments** tab — same as detail with the addition of upload via the drop zone (drag-and-drop or click to browse).
5. **Release** tab — editable release version, deployment date.
6. **Save** action persists the change and shows a success toast; **Cancel** discards and returns to the previous page.
7. The history audit log records every field change with author, before-value, after-value, and timestamp.

### Validation Rules
- Status changes are restricted by the configured Status Workflow (US-WF-001). Dropdown shows only legal next statuses for the current state.
- `Project`, `Environment`, `Severity`, `Priority`, `Status`, `Assigned To` are required.
- `Module` is optional but recommended.
- `Description` supports up to 5000 characters.
- Steps/Expected/Actual results are individually optional but at least Steps + Actual should be present for the defect to be sent to a developer.
- File attachments: allowed types `png, jpg, jpeg, pdf, doc, docx, txt, log, json`; max size 10 MB per file (configurable).

### Error Handling & Edge Cases
- Disallowed status transition → button disabled with tooltip `Transition not permitted by workflow.`
- Concurrent edit conflict → on save, if the underlying record changed since the user opened it, show a `This defect was updated by <user> at <time>. Reload to see the latest version. [Reload] [Overwrite]` dialog.
- Reassigning to an inactive user → block with `That user is inactive.`
- Closed/Not-a-Defect/Reopened transitions trigger appropriate audit entries and notifications.

---

## US-DEF-004 — Create a new defect

**As a** QA tester
**I want to** raise a new defect with all required information
**So that** developers and leads can pick it up and act on it.

### Description
The Create Defect page (`defect_create.html`) is opened from the **Create Defect** button on the Defects screen. It uses the same form layout as Edit Defect (US-DEF-003) but with empty fields and no audit history yet.

### Acceptance Criteria
1. Page header `Create Defect`.
2. Form fields (with `*` for required):
   - `Title*` (free text)
   - `Description*` (multiline)
   - `Project*` (dropdown)
   - `Module / Component` (free text)
   - `Environment Identified*` (dropdown — DEV/SIT/UAT/Pre-Prod/PROD)
   - `Severity*` (dropdown — Critical/High/Medium/Low)
   - `Priority*` (dropdown — P1/P2/P3/P4)
   - `Status*` (dropdown — defaults to `Assigned` per the workflow start state; demo shows `Assigned` by default)
   - `Assigned To*` (dropdown of active users)
   - `Created By` (auto-populated with the logged-in user, read-only)
   - `Steps to Replicate` (multi-line)
   - `Expected Result*`
   - `Actual Result*`
   - `Attachments` (drop zone, optional)
   - `Release Version` (dropdown)
3. **Save / Create Defect** button persists the new defect, generates a sequential `DF-XXXX` ID, and navigates to the Defect Detail page for the new record.
4. **Cancel** discards and returns to `defect_list.html`.

### Validation Rules
- All fields marked `*` must be filled before Save is enabled.
- Title length: 5–200 characters.
- Description length: 10–5000 characters.
- Severity → Priority recommendation: if Severity = Critical, default Priority = P1; warn if user picks lower priority.
- The starting Status must be a valid "start node" of the Status Workflow (typically `Assigned` or `New`).
- The chosen Environment must be one of the active environments configured under Parameters → Environments.

### Edge Cases
- Duplicate detection (optional enhancement) — if Title closely matches an existing open defect on the same Project + Environment, show `Possible duplicate of DF-XXXX. View?`
- Saving with invalid fields → keep user on the form, scroll to first error, highlight all invalid fields.
- Network failure on save → preserve form state in browser storage and show retry banner.

---

## US-DEF-005 — Collaborate via comments and history

**As a** team member working on a defect
**I want to** add comments and see a complete history of changes
**So that** the defect record is a single source of truth for collaboration and audit.

### Description
At the bottom of every Defect Detail / Edit page sits the **Collaboration & Audit** card with two tabs: `Comments` and `History`. Comments observed in demo:
- "Confirmed in SIT and UAT. The calculation endpoint returns a different tax component after refresh." — Omar Salem, 2026-04-22 10:14
- "Investigating cached invoice summary versus recalculated values." — Aisha Khan, 2026-04-22 13:45

### Acceptance Criteria
1. **Comments** tab lists comments newest-first or oldest-first (configurable; demo shows oldest-first chronologically).
2. Each comment row shows:
   - Author name (bold).
   - Comment body (free text, supports line breaks).
   - Timestamp `YYYY-MM-DD HH:mm`.
3. A composer input at the bottom (visible only to authenticated users) lets the user type and submit a new comment.
4. Submitted comment appears immediately (optimistic update) and is persisted server-side.
5. Comment edit / delete: optional — at minimum, comments are immutable post-creation; if editable, an `(edited)` marker and edit history are required.
6. **History** tab shows an immutable audit trail of every change to the defect:
   - Status changes (`Status: Assigned → In Progress`).
   - Field changes (`Assigned To: Omar Salem → Aisha Khan`).
   - File attachments uploaded / removed.
   - Comment add / edit (if editable).
   - Each entry includes author, timestamp, and human-readable change summary.

### Validation / Edge Cases
- Comment body required, minimum 1 char, maximum 2000 chars.
- Posting an empty comment is blocked client-side and server-side.
- @mentions of usernames (optional enhancement) should notify the mentioned user.
- History should never be editable.
- If a deleted user authored a comment, render their name as `(deleted user)`.

---

## US-DEF-006 — Sort and paginate the defect list

**As a** QA member with hundreds of defects
**I want to** sort by any column and page through results
**So that** I can rapidly locate or scan defects in any order.

### Acceptance Criteria
1. Every column header in the Defect Records table has a sort arrow indicator.
2. Clicking a header toggles `asc → desc → none` (or `asc → desc → asc`).
3. Default sort: `Created Date` descending (newest first).
4. Sort is preserved when filters change.
5. Pagination footer shows `Previous | Page X of Y | Next`.
6. Page size default = 10. (Optional enhancement: allow user to change to 25/50/100.)
7. Sorting and pagination both respect the active filters and Data Context.

### Edge Cases
- Sorting by `Severity` or `Priority` should sort by their semantic order (Critical > High > Medium > Low; P1 > P2 > P3 > P4), not alphabetical.
- Sorting by `Status` should follow the workflow order (New → Assigned → In Progress → Fixed → Retest → Closed) rather than alphabetical.
- Empty result with paginated URL (`?page=5`) → reset to page 1 with a notice.
