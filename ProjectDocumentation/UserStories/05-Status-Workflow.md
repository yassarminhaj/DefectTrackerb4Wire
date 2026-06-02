# Feature: Status Workflow

**Application:** Defect Tracker — QA Defect Lifecycle Management Tool
**Source video:** `StatusWorflow/2026-05-09 19-34-16.mp4`
**Screen covered:** `status_workflow.html` (workflow editor) and the downstream effect on `defect_create.html` / `defect_edit.html`

The Status Workflow feature lets administrators define and visualise the legal transitions between defect statuses. Defect status dropdowns elsewhere in the application are constrained by this workflow.

---

## US-WF-001 — View and edit the defect status workflow

**As an** administrator (QA lead or process owner)
**I want to** see the defect lifecycle as a visual graph and modify the legal transitions between statuses
**So that** the team is forced to follow the agreed defect lifecycle and cannot move defects through invalid jumps.

### Description
The Status Workflow page (`status_workflow.html`) shows a `Workflow Editor` panel with the helper line "Process nodes define defect statuses and arrows define allowed transitions." On the right are four actions: `Add Process`, `Save Workflow` (primary, dark filled), `Reset / Clear Canvas`, `Delete Selected`.

Below that is a large interactive canvas showing the configured node graph. Observed nodes:
- `Assigned`, `InProgress`, `Rejected`, `Fixed`, `Test`, `Closed`.

Observed allowed transitions (listed at bottom of the canvas):
- Assigned → InProgress
- InProgress → Fixed
- InProgress → Rejected
- Fixed → Test
- Test → Closed
- Test → InProgress
- Closed → No next status
- Rejected → No next status

Helpful tip overlay: `Tip: double-click empty canvas to pan.`

### Acceptance Criteria
1. **Editor toolbar** is fixed at the top of the canvas with:
   - `Add Process` — adds a new status node (opens an inline name prompt or modal).
   - `Save Workflow` — persists the current node + edge configuration.
   - `Reset / Clear Canvas` — restores the last saved configuration after confirmation.
   - `Delete Selected` — removes the currently selected node or edge after confirmation.
2. **Canvas interactions:**
   - Drag a node to reposition it.
   - Click a node to select it (visual highlight).
   - Drag from a node's connection handle to another node to create a directional transition (arrow with arrowhead).
   - Double-click empty canvas to pan; pinch / wheel to zoom; `+` / `–` buttons in the canvas top-right for explicit zoom.
   - Click an arrow to select it; press Delete or use `Delete Selected` to remove it.
3. **Node defaults:**
   - Every workflow must have at least one node with the role "start" (the default starting status when a defect is created — typically `Assigned` or `New`).
   - "Terminal" nodes (no outgoing transitions) such as `Closed` and `Rejected` are explicitly listed as "No next status" beneath the canvas.
4. **Allowed Transitions panel** under the canvas lists every directed edge as a chip (e.g. `Assigned -> InProgress`). It also lists terminal nodes as `<Status> -> No next status`.
5. **Save Workflow** validates and persists the graph. Validation rules described below.
6. After Save, the new workflow takes effect immediately:
   - The Status dropdown on Create Defect (`defect_create.html`) shows only valid start statuses.
   - The Status dropdown on Edit Defect (`defect_edit.html`) shows only the legal next statuses for the defect's current state.
7. The video confirms the integration: when editing `DF-1042`, the Status dropdown shows `In Progress, Fixed, Developer Rejected, Assigned Again` — i.e. only the workflow-permitted next statuses for its current state.

### Validation Rules (on Save)
- At least one node must exist.
- At least one node must be marked as the **start** (otherwise new defects cannot be created).
- Every non-terminal node should have at least one outgoing edge — otherwise warn `Node "<X>" has no transitions and will be a dead-end.` (warning, not error).
- No duplicate node names (case-insensitive).
- No duplicate edges between the same two nodes in the same direction.
- Self-loops (`X → X`) are allowed only if explicitly permitted (default: blocked).
- Disconnected components are allowed but warn the admin.

### Error Handling & Edge Cases
- Removing a node that is the current status of one or more defects → show blocking error: `Cannot delete "<X>" — N defects are currently in this status. Move them first.`
- Removing an edge that is the only path out of a status → warn but allow.
- Reset / Clear Canvas → confirm `Discard unsaved changes?`
- Save when there are validation errors → highlight offending nodes/edges with red outline; do not persist.
- Concurrency: if another admin saved a different workflow since this user opened the editor, show a stale-state warning and offer to reload.
- Browser refresh with unsaved changes → `beforeunload` warning.

### Non-functional / UX
- Nodes are pill-shaped with a green border and dark text on a light green background.
- Arrows have arrowheads indicating direction.
- The canvas should support at least 50 nodes without performance degradation.
- The full workflow must render without horizontal scrolling on a 1280px viewport (auto-fit-to-screen on first load).

---

## US-WF-002 — Constrain Status dropdowns by the workflow

**As a** developer or QA editing a defect
**I want to** see only the next-status options that the workflow permits
**So that** I cannot accidentally move a defect into an invalid state and break the lifecycle.

### Description
This story captures the contract between the Status Workflow definition (US-WF-001) and the Defect Create / Edit screens (US-DEF-003, US-DEF-004).

### Acceptance Criteria
1. **Create Defect (`defect_create.html`)**
   - The `Status` dropdown is pre-populated with the workflow's start status (e.g. `Assigned`).
   - If multiple start statuses are configured, the dropdown lists all of them.
2. **Edit Defect (`defect_edit.html`)**
   - The `Status` dropdown lists exactly: the current status (so it can be left unchanged) plus every status reachable via a single allowed transition from the current status.
   - Statuses that are not legal next steps are NOT shown in the dropdown (verified in demo: editing DF-1042 in `In Progress` shows only `In Progress`, `Fixed`, `Developer Rejected`, `Assigned Again`).
3. **Detail page** badge colours map to status semantics (Closed = green, In Progress = green-blue, Reopened = red, Assigned = light grey, etc.).
4. Changing status persists immediately on Save and writes a History entry: `Status: <from> → <to>`.

### Validation / Edge Cases
- Server-side enforcement: even if the client sends a disallowed status, the API rejects it with `400 Invalid status transition from <X> to <Y>`.
- If the workflow is changed such that the current status of an existing defect now has no legal next steps (terminal), the defect is "stuck" — surface those defects in an admin report.
- If a status is renamed in the workflow editor, all existing defects with that status retain the new name automatically (renaming is a label update; underlying status ID is stable).

---

## US-WF-003 — Map of demonstrated lifecycle (reference)

**Reference, not a backlog item.** The workflow demonstrated in the videos models the following defect lifecycle. Use it as the default "happy-path" workflow when bootstrapping a new tenant.

```
        ┌─────────┐      ┌────────────┐      ┌────────┐      ┌──────┐      ┌────────┐
        │ Assigned│ ───▶ │ InProgress │ ───▶ │ Fixed  │ ───▶ │ Test │ ───▶ │ Closed │
        └─────────┘      └────────────┘      └────────┘      └──────┘      └────────┘
                              │   ▲                              │
                              ▼   └──────────────────────────────┘   (Test → InProgress = retest fail)
                          ┌──────────┐
                          │ Rejected │   (terminal — "Developer Rejected" / "Not a Defect")
                          └──────────┘
```

Additional statuses observed in defect data (badges) that should be mappable in the workflow editor: `New`, `Assigned Again`, `Reopened`, `Developer Rejected`, `Not a Defect`, `Retest`. A complete default workflow may include:

- `New → Assigned`
- `Assigned → In Progress | Assigned Again`
- `In Progress → Fixed | Developer Rejected | Not a Defect`
- `Fixed → Retest`
- `Retest → Closed | Reopened`
- `Reopened → Assigned`
- `Closed → Reopened` (escape hatch)
- `Developer Rejected → Assigned Again`
- `Assigned Again → In Progress`
- `Not a Defect → (terminal)`

Use this as a guide for the seed data and for the editor's "Reset to default" action (optional).
