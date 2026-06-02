# Feature: Parameters (Master Data) — Projects, Users, Environments

**Application:** Defect Tracker — QA Defect Lifecycle Management Tool
**Source video:** `ParamFeatures/2026-05-09 19-39-31.mp4`
**Screens covered:** `projects.html`, `users.html`, `environments.html`

The Parameters feature lets administrators manage the master data the rest of the application depends on: Projects, Users, and Environments.

---

## US-PARAM-001 — Manage Projects

**As an** administrator
**I want to** create, edit, activate and deactivate projects
**So that** defect raisers and reporters always have an accurate, controlled list of projects to choose from.

### Description
The Projects screen (`projects.html`) shows the page title `Projects` and a `Project List` panel containing a table of all projects and an `+ Add Project` button (top-right, dark filled, pill).

Existing demo projects:
- `Claims Portal` — Customer claim intake and processing workflow — **Active**
- `Billing Core` — Invoice, tax and payment calculation services — **Active**
- `Mobile QA` — Mobile application regression and release testing — **Active** (later toggled Inactive in the demo)
- `Legacy CRM` — Legacy support and controlled maintenance — **Inactive**

### Acceptance Criteria
1. **Project List** columns: `Project Name`, `Description`, `Status` (pill: green `Active` or grey `Inactive`), `Actions` (Edit button).
2. **+ Add Project** opens an inline editor row at the top of the table with:
   - `Project name` (text input, required).
   - `Short project description` (text input, max ~200 chars, optional).
   - `Status` segmented selector (`Active` / `Inactive`, default Active).
   - `Save` and `Cancel` actions on the row.
3. While the inline editor is open, the `+ Add Project` button is replaced by a `– Cancel` button to abort.
4. Clicking **Save** validates the row, persists the project, removes the editor row, and inserts the new project into the list.
5. **Edit** turns a project row into the same inline-editable form (in place) with Save / Cancel.
6. Toggling a project's Status to **Inactive** must:
   - Remove it from the Project dropdowns in defect creation/editing screens.
   - Keep historical defects associated with that project visible and queryable.
7. Project dropdown order in defect screens follows alphabetical order; inactive projects are excluded.

### Validation Rules
- `Project name`: required, 2–60 chars, must be unique (case-insensitive).
- `Description`: optional, max 200 chars, single line.
- `Status`: required (Active/Inactive).
- An admin cannot delete a project that has defects (must deactivate instead).

### Edge Cases
- Saving a duplicate name → inline error `A project with this name already exists.`
- Cancelling the inline editor discards changes and restores the row's previous state (for edit) or removes the row (for add).
- Deactivating a project should warn: `N open defects will remain visible but no new defects can be raised against this project. Continue?`

---

## US-PARAM-002 — Manage Users

**As an** administrator
**I want to** create, edit, activate, deactivate, and reset passwords for users
**So that** only the right people can access the tool and be assigned defects.

### Description
The Users screen (`users.html`) shows the page title `Users` and a `User List` panel containing a table of all users and an `+ Add User` button (top-right, dark filled, pill).

Existing demo users:
- `Aisha Khan` — aisha.khan@example.com — username `aisha.khan` — **Active**
- `Omar Salem` — omar.salem@example.com — username `omar.salem` — **Active**
- `Leena Faris` — leena.faris@example.com — username `leena.faris` — **Active**
- `Fahad Noor` — fahad.noor@example.com — username `fahad.noor` — **Inactive** (later toggled in demo)

### Acceptance Criteria
1. **User List** columns: `Name`, `Email`, `Username`, `Status` pill (green Active / grey Inactive), `Actions` (`Edit` button + `Password` button).
2. **+ Add User** opens an inline editor row with the fields:
   - `Full name` (required)
   - `Email` (required, valid email)
   - `Username` (required, unique)
   - `Status` (Active/Inactive — default Active)
   - `Save` and `Cancel`.
3. **Edit** turns a row into the inline-editable form for that user.
4. **Password** action opens a separate dialog `Reset password for <user>` with two fields `New password` and `Confirm new password` plus a `Send password reset email` toggle.
5. Deactivating a user must:
   - Remove them from the **Assigned To** dropdown on Create/Edit Defect.
   - Block their login (see US-LOGIN-001 error handling).
   - Preserve historical attribution (their name still appears on existing defects, comments, and history).
6. Profile menu (bottom-left avatar) for the currently signed-in user shows the username (e.g. `qa.user`), Context selector `Test | Prod | All`, and a `Logout` action.

### Validation Rules
- `Name`: required, 2–80 chars.
- `Email`: required, valid email format, unique (case-insensitive).
- `Username`: required, 3–30 chars, lowercase letters/numbers/dot/underscore only, unique.
- `Password`: required, ≥8 chars, must contain a mix of letters, numbers, and one special character; new and confirm must match.
- `Status`: required.

### Edge Cases
- Duplicate email or username → inline error `A user with this <field> already exists.`
- Reset password while user is logged in → on next request the session is invalidated and they must re-authenticate.
- Cannot deactivate the last active admin (system-level safeguard).
- An assignee on open defects gets deactivated → on save, prompt: `User has N open defects assigned. Reassign before deactivating? [Reassign…] [Deactivate anyway]`.

---

## US-PARAM-003 — Manage Environments

**As an** administrator
**I want to** maintain the list of environments and their descriptions
**So that** defect raisers can correctly classify where each defect was found.

### Description
The Environments screen (`environments.html`) shows the page title `Environments` and an `Environment List` panel with an `+ Add Environment` button (top-right).

Existing demo environments:
- `DEV` — Developer integration and early validation — **Active**
- `SIT` — System integration testing environment — **Active**
- `UAT` — User acceptance testing with business users — **Active**
- `Pre-Prod` — Production-like release validation — **Active**
- `PROD` — Production defect tracking — **Active**

### Acceptance Criteria
1. **Environment List** columns: `Name`, `Description`, `Status` pill (Active/Inactive), `Actions` (Edit).
2. **+ Add Environment** opens an inline editor with `Name` (required), `Description` (optional), `Status` (Active/Inactive). Save/Cancel.
3. **Edit** flips a row into the editable form.
4. Environment list drives:
   - The `Environment Identified` dropdown on Create/Edit Defect.
   - The `Environment` filter on Defects screen and Dashboard.
   - The Data Context grouping on Login (Test = DEV/SIT/UAT, Prod = PROD).
5. The grouping rules for Data Context (`Test = DEV/SIT/UAT`, `Prod = PROD`, others into "Pre-Prod"/"All") must be configurable or, at minimum, documented and consistent.

### Validation Rules
- `Name`: required, 1–20 chars, unique (case-insensitive). Convention: uppercase short codes (`DEV`, `SIT`, `UAT`, `Pre-Prod`, `PROD`).
- `Description`: optional, max 200 chars.
- `Status`: required.
- Cannot delete an environment that has defects raised against it (must deactivate).

### Edge Cases
- Renaming an environment must update labels everywhere it appears (charts, filters, defect rows). The internal ID should not change.
- Deactivating `PROD` should be blocked or strongly warned (`Deactivating PROD will remove production defect tracking. Continue?`).
- A new environment added should automatically be selectable in defect filters/dashboards on next refresh.

---

## US-PARAM-004 — Profile menu and context switching mid-session

**As a** signed-in user
**I want to** see my identity and switch Data Context without logging out
**So that** I can move between Test, Prod, and All views fluidly.

### Description
The bottom-left of the side navigation shows the avatar / initials (`qa`). Clicking it opens a popover with the username, the Data Context selector (`Context: Test | Prod | All`), and a `Logout` action (observed in `ParamFeatures` frame_017).

### Acceptance Criteria
1. Avatar in side nav opens the profile popover.
2. Popover content:
   - Username + person icon.
   - Heading `Context` followed by the three options `Test | Prod | All`. The currently active context is underlined / highlighted.
   - `Logout` link.
3. Clicking a different context refreshes all data (KPIs, charts, table) on the currently visible screen and persists the change for the rest of the session.
4. `Logout` ends the session (US-LOGIN-003).
5. The popover closes when the user clicks outside it or presses Escape.

### Validation / Edge Cases
- Switching context while a form is dirty (e.g. mid-edit on a defect) → confirmation prompt before the data refresh.
- If user lacks permission for `Prod` context, that option is disabled with tooltip `You do not have permission to view PROD data.`
