# Feature: Login & Authentication

**Application:** Defect Tracker — QA Defect Lifecycle Management Tool (by Improve Software Labs)
**Source videos:** `LoginFeature/2026-05-09 17-15-09.mp4`, `LoginFeature/2026-05-09 17-22-39.mp4`
**Screens covered:** `login.html`, post-login redirect to `dashboard.html`

---

## US-LOGIN-001 — Authenticate to the Defect Tracker

**As a** QA team member (tester, lead, developer, or stakeholder)
**I want to** sign in to the Defect Tracker with my username and password
**So that** I can access defect data scoped to my organisation and role.

### Description
The login screen is the entry point of the application. It presents a centred card containing the product brand ("Defect Tracker — QA Defect Lifecycle Management Tool"), a username input, a password input, a "Data Context" segmented selector, and a primary "Login" button. A footer line reads "Solution By © Improve Software Labs". The browser saved-info popover may appear over the password field on focus — this should not interfere with submission.

### Acceptance Criteria
1. **Page composition**
   - The page header shows the page title `Login | Defect Tracker` and the favicon "DT".
   - A centred card displays the brand text **"Defect Tracker"**, the tagline **"QA Defect Lifecycle Management Tool"**, and a "DT" logo badge in the top-right of the card.
   - The card contains, in order: `Username` field, `Password` field, `Data Context` selector, and a full-width **Login** button.
   - The footer of the page shows "Solution By © Improve Software Labs".
2. **Username field**
   - Label: `Username`. Placeholder text: `qa.user`.
   - Free-text input, single line, max length 64 characters.
   - Required for submission.
3. **Password field**
   - Label: `Password`. Placeholder text: `Password`.
   - `type="password"` — characters masked.
   - Required for submission.
   - Browser's saved-credentials autofill must work (the demo shows the credential picker appearing).
4. **Data Context selector**
   - A three-option segmented control labelled `Data Context`. The options are:
     - **Test** — sub-label `DEV, SIT, UAT` (selected by default).
     - **Prod** — sub-label `PROD only`.
     - **All** — sub-label `Merged view`.
   - Exactly one option is selected at all times.
   - The selected option is visually highlighted with a dark filled background and white text.
   - Selection is persisted in the user session and carried into every subsequent screen (dashboard, defect list, etc.) until the user changes it from the in-app profile menu.
5. **Login submission**
   - Clicking **Login** submits Username + Password + Data Context to the auth endpoint.
   - On success, the browser navigates to `dashboard.html` and the application loads with the chosen Data Context applied.
   - The dashboard data must be filtered by the chosen context — verified in the demo: switching to **Prod** before login produces a different KPI set (e.g. Total Defects = 2 instead of 14, all flagged "PROD").

### Workflow / Interaction Flow
1. User opens `login.html`.
2. User types or autofills the username (e.g. `qa.user`).
3. User types or autofills the password.
4. User selects the Data Context: **Test**, **Prod**, or **All** (defaults to Test).
5. User clicks **Login**.
6. System validates credentials.
7. On success → navigate to Dashboard with chosen context active.
8. On failure → stay on login page and show an error message.

### Validation Rules
- **Username:** required, 1–64 chars, no leading/trailing whitespace, lowercase recommended (matches placeholder pattern `qa.user`).
- **Password:** required, masked, minimum length per organisation policy (8+).
- **Data Context:** required, exactly one of {Test, Prod, All}.
- The **Login** button should be disabled (or trigger inline validation) if Username or Password is empty.

### Error Handling & Edge Cases
- Invalid credentials → show inline error: `Invalid username or password.` Do not reveal which field is wrong.
- Account inactive (see Users management screen — users can be `Inactive`) → show `Your account is inactive. Contact your administrator.`
- Network/server failure → show `Unable to reach the server. Please try again.`
- If the user opens the login page while already authenticated, redirect straight to Dashboard with the previously chosen context.
- Browser autofill: pre-filled username + password should still trigger the standard validation and Submit flow.
- Multiple rapid clicks on Login must not double-submit.
- Caps-lock indicator should appear on the password field if caps lock is on.
- Rate-limit: after N failed attempts within M minutes, show `Too many attempts. Please try again in X minutes.`

### Non-functional / UI Notes
- Card is horizontally and vertically centred on a light grey background.
- Inputs have light borders, subtle shadow, rounded corners; the **Login** button is dark grey/charcoal with white text.
- The page is fully responsive (the demo runs in a desktop browser; mobile breakpoints should reflow the card to full-width).

---

## US-LOGIN-002 — Choose the Data Context that scopes my session

**As a** QA team member who works across multiple environments
**I want to** select between Test, Prod, and All data contexts at login
**So that** the dashboards, defect lists and reports I see are scoped to the right environment family for my current task.

### Description
The Data Context selector partitions the visible defect dataset:
- **Test** restricts the application to defects raised in DEV, SIT, and UAT environments.
- **Prod** restricts the application to defects raised in PROD only.
- **All** shows a merged view of every environment.

This is demonstrated in the second login video, where switching from Test → Prod (or All) and logging in produces a different dashboard (e.g. Total Defects went from 14 → 2 → 16 across the contexts, confirming a real data-filter is applied).

### Acceptance Criteria
1. The selector defaults to **Test** every time the login page is rendered, unless a session-restore mechanism remembers a prior choice.
2. The selected context is passed to the dashboard and persists for the entire session.
3. All KPI cards, charts, filters, and the defect summary table on every screen respect the chosen context.
4. The user can change the context after login from the profile menu (bottom-left avatar in the side nav, see frame_017 of `ParamFeatures` — the popover shows `Context: Test | Prod | All`). Changing context immediately re-filters all visible data.
5. The currently active context is visible in the user's profile menu so they can confirm what they're viewing.

### Validation / Edge Cases
- A user without permission to a particular context should see that option disabled (e.g. testers may not have `Prod` access).
- Switching context mid-session should not lose unsaved form data; if there is unsaved work, prompt: `Switching context will reload data. Discard unsaved changes?`

---

## US-LOGIN-003 — Sign out of the Defect Tracker

**As a** signed-in user
**I want to** log out from the application
**So that** my session is terminated and no one else using my machine can access defect data.

### Description
The profile menu (bottom-left of the side navigation) shows the username (e.g. `qa.user`), the current Data Context, and a **Logout** action — confirmed in `ParamFeatures` frame_017.

### Acceptance Criteria
1. Clicking the profile avatar in the bottom-left of the side nav opens a popover with:
   - Username (e.g. `qa.user`) and a person icon.
   - `Context` line with selectable values `Test | Prod | All`.
   - A **Logout** action.
2. Clicking **Logout** terminates the session, invalidates any auth cookie / token, and redirects to `login.html`.
3. After logout, the back button must not restore an authenticated page; protected URLs must redirect to login.

### Edge Cases
- Logout while a save is in flight → show `You have unsaved changes. Logout anyway? [Cancel] [Logout]`.
- Concurrent sessions in different tabs should all be invalidated when logout is triggered (or, at minimum, the next protected request from any other tab redirects to login).
