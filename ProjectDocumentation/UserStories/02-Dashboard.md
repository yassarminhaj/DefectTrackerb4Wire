# Feature: Dashboard

**Application:** Defect Tracker — QA Defect Lifecycle Management Tool
**Source videos:** `DashboardFunctionality/2026-05-09 19-28-18.mp4`, `DashboardFunctionality/2026-05-09 19-31-06.mp4`
**Screen covered:** `dashboard.html`

The dashboard is the primary landing page after login. It surfaces high-level KPIs, drillable charts, custom user-built charts, a filter bar, and a paginated defect summary table — all scoped to the active Data Context.

---

## US-DASH-001 — View Defect KPIs at a glance

**As a** QA lead or stakeholder
**I want to** see five headline KPIs the moment I land on the dashboard
**So that** I can immediately assess overall quality posture without drilling into reports.

### Description
The top of the dashboard displays five KPI cards in a single row:
1. **Total Defects** — total count in the current context (e.g. `14`).
2. **Open Defects** — count + percentage (e.g. `11`, `79% of view`).
3. **Fixed Defects** — count + sub-label "Ready for retest" (e.g. `2`, `14% of view`).
4. **Closed Defects** — count + sub-label "0% of view" or similar.
5. **High Priority Open** — count + sub-label "P1/P2 still open" (e.g. `9`).

### Acceptance Criteria
1. Each card shows a large numeric value, a one-line label, and a smaller secondary line (percentage of total or a contextual sub-text).
2. Values reflect the active **Data Context**: in Test context Total = 14, in Prod = 2, in All = 16 (verified across the demo videos).
3. KPI cards are clickable and act as a quick-filter:
   - Clicking **Fixed Defects** appends `?kpi=fixed` to the URL, applies a server-side fixed-status filter to the dashboard data and the summary table (Total drops to "2 of 16", Open shows "2 of 3", etc.).
   - Clicking **Open Defects** appends `?kpi=open` and shows only open-status defects (Open = 13 of 16 in the demo).
   - The card visually indicates the active KPI filter and other charts/widgets refresh accordingly.
4. The defect summary table at the bottom updates to "Showing 1-10 of N filtered defects" when a KPI filter is active.
5. There must be a way to clear the KPI filter (e.g. clicking the active KPI again, the Clear Filters action, or removing the URL parameter).

### Validation / Edge Cases
- KPI values must be in sync with the underlying defect store; if the store is empty in the current context, every card shows `0`.
- Percentages should be rounded to whole numbers and never exceed 100%.
- A KPI click must not lose any filters the user has already applied — it should compose with them.
- Display a loading skeleton if data is still being fetched.

---

## US-DASH-002 — View built-in distribution charts

**As a** QA analyst
**I want to** see how defects are distributed by Status, Severity, Environment, and Release
**So that** I can spot concentration patterns and quality risks.

### Description
Below the KPI row the dashboard shows a grid of pre-built widgets. Each widget can be expanded, collapsed (chevron icon) or removed (X). Built-in widgets observed:
- **Defects by Status** (donut/pie) — categories: `Assigned`, `Assigned Again`, `Closed`, `Developer Rejected`, `Fixed`, `In Progress`, `New`, `Not a Defect`, `Reopened`, `Retest`. Sub-label: `N defects in current view`.
- **Defects by Severity** (donut/pie) — categories: `Critical`, `High`, `Low`, `Medium`.
- **Defects by Environment** (donut/pie) — categories: `DEV`, `PROD`, `Pre-Prod`, `SIT`, `UAT`.
- **Defects by Release** (horizontal bar) — buckets by release version (e.g. `2026.02`, `2026.03`, `2026.04`, `2026.05`).
- **Created Defect Trend** (line chart) — defects created per release/period.

### Acceptance Criteria
1. Each widget has a header with title, a count sub-label (e.g. "16 defects in current view"), an expand/collapse toggle, and a close (X) action.
2. Each chart's legend lists every category with a coloured swatch.
3. Hovering a chart segment shows the exact count and percentage in a tooltip.
4. Clicking a chart segment applies that value as a dashboard filter (e.g. clicking the `Fixed` slice filters the table to fixed defects). This is consistent with how KPI cards behave.
5. Closing a widget hides it for the session; user-built widgets are described in US-DASH-004.
6. All widget counts must equal the filtered total (sum of segments = "N defects in current view").
7. Empty data → render the chart container with a `No data` placeholder rather than collapse the widget.

### Edge Cases
- Categories with 0 defects are omitted from the chart but still listed in the legend (greyed).
- Legends must wrap onto multiple lines on narrow viewports.

---

## US-DASH-003 — Apply dashboard filters

**As a** QA member triaging defects
**I want to** narrow the dashboard to a specific subset using multiple filter criteria
**So that** the KPIs, charts, and table reflect only the slice I care about.

### Description
A **Dashboard Filters** strip sits between the chart grid and the defect summary table. It defaults to a collapsed state showing `Expand | Clear Filters | Export CSV`. When expanded it reveals two rows of filter inputs.

### Acceptance Criteria
1. Filter bar shows three actions on the right: **Expand/Collapse** toggle, **Clear Filters**, **Export CSV**.
2. **Expand** reveals the following filter inputs (in this layout):
   - Row 1: `Search` (free text — placeholder "Defect ID, title, notes"), `Project` (dropdown, default "All Projects"), `Environment` (dropdown, default "All Environments"), `Status` (dropdown, default "All Statuses").
   - Row 2: `Severity` (dropdown, default "All Severities"), `Priority` (dropdown, default "All Priorities"), `Assigned To` (dropdown, default "Anyone"), `Release Version` (dropdown, default "All Releases").
   - Row 3: `Created From` (date), `Created To` (date).
3. Filters auto-apply OR there is an Apply button — both KPIs, charts, and the summary table refresh together.
4. The summary table heading updates from "Showing 1-10 of N defects" to "Showing 1-N of M filtered defects" when filters are active.
5. **Clear Filters** resets every input back to its default and removes URL filter params.
6. **Export CSV** downloads the currently filtered defect set as `defects.csv` with the visible columns (Defect ID, Title, Project, Environment, Severity, Priority, Status, Assigned To, Release Version, Created By, Created Date).
7. Filter URL state — selected filters should be reflected in the URL query string (verified: clicking a chart segment produced `?environment=DEV` in the demo) so the view is shareable / bookmarkable.

### Validation / Edge Cases
- `Created From` cannot be later than `Created To`. If invalid, show inline error and disable Apply.
- Search is case-insensitive and matches Defect ID exact, partial title, partial notes.
- Combining filters → apply with logical AND across categories, OR within a category if multi-select.
- Filtered result of zero defects → table shows `No defects match your filters.` and Export CSV is disabled.
- Export CSV must respect the active **Data Context** (Test/Prod/All) and the active filters.

---

## US-DASH-004 — Build a custom chart

**As a** QA lead
**I want to** add my own chart configurations to the dashboard
**So that** I can visualise defect data in the cuts that matter to my team.

### Description
The dashboard includes an **Add Chart** capability that opens a modal allowing the user to define a chart from scratch. The Add Chart modal contains:
- `Chart Title` (free text, placeholder "Example: UAT defects by status")
- `Chart Type` (dropdown — observed values: `Bar`, `Horizontal Bar`, `Stacked Bar`, `Donut`, `Pie`, `Line`)
- `Group By` (dropdown — Status, Severity, Environment, Priority, Project, Release, Assigned To, etc.)
- When `Stacked Bar` is selected, an additional `Stack By` dropdown appears (observed in frame_008 of the first dashboard video).
- Buttons: `Cancel`, `Add Chart`, top-right `Close`.

### Acceptance Criteria
1. Clicking **Add Chart** (icon at the top of the chart area) opens the modal.
2. **Chart Title** is required; max length 80 chars.
3. **Chart Type** options: Bar, Horizontal Bar, Stacked Bar, Donut, Pie, Line. Defaults to `Bar`.
4. **Group By** is required; options are all categorical fields of a defect (Status, Severity, Environment, Priority, Project, Release Version, Assigned To, Created By, Module).
5. When Chart Type = `Stacked Bar`, the form must show a third required dropdown **Stack By** with the same option list as Group By.
6. **Add Chart** validates (title not empty, group by selected, stack by selected if stacked) then closes the modal and inserts the new widget into the chart grid.
7. The new chart obeys the active **Data Context** and dashboard filters.
8. **Cancel** and the top-right **Close** discard changes and close the modal.
9. New charts can be removed via the chart's X icon and rearranged (drag handle visible on each chart).
10. Custom charts persist across sessions for the user (saved to user preferences / dashboard layout).

### Validation / Edge Cases
- Disallow adding two charts with identical title in the same dashboard layout.
- If Group By field has only one distinct value in the current data set, render the chart with a single segment / bar (do not error).
- If Stack By and Group By are the same field, show inline error: `Stack By must be different from Group By.`
- Modal must be keyboard-dismissible (Escape) and trap focus when open.

---

## US-DASH-005 — Browse the Defect Summary Table

**As a** QA member
**I want to** see a paginated table of defects under the charts
**So that** I can scan the underlying records without leaving the dashboard.

### Description
At the bottom of the dashboard sits the **Defect Summary Table**. It mirrors the filtered set used by the charts.

### Acceptance Criteria
1. Header reads `Defect Summary Table` with the right-aligned counter `Showing 1-10 of N defects` (or `... of N filtered defects` when filters are active).
2. Columns visible: `Defect ID`, `Title`, `Project`, `Environment`, `Severity` (coloured pill: Critical/High/Medium/Low), `Priority` (P1/P2/P3/P4), `Status` (coloured badge: New, Assigned, Assigned Again, In Progress, Fixed, Retest, Closed, Reopened, Developer Rejected, Not a Defect), `Assigned To`, `Release Version`, `Created By`, `Created Date`.
3. Default page size = 10. Pagination footer shows `Previous | Page X of Y | Next`.
4. Each row is clickable and navigates to the Defect Detail page for that defect (passing `?id=DF-XXXX&back=dashboard.html`).
5. The table respects every active filter (KPI, chart, dashboard filter, Data Context).
6. Status, Severity, and Priority badges use the colour palette consistent with the rest of the app (Critical/High = red, Medium = orange/amber, Low = light, Closed/Fixed = green, etc.).

### Edge Cases
- 0 results → show empty state `No defects match your filters.` with a `Clear Filters` shortcut.
- Sorting on dashboard table is optional but desirable — clicking a column header should sort ascending/descending.
- Long titles should truncate with ellipsis and show full text on hover.
