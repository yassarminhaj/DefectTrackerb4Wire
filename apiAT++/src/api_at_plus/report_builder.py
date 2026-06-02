import html
import json
from datetime import datetime
from pathlib import Path


def latest_result_file(bundle) -> Path:
    results_dir = bundle.root / "projects" / bundle.project / "results"
    files = sorted(results_dir.glob("*.results.json"), key=lambda p: p.stat().st_mtime, reverse=True)
    if not files:
        raise FileNotFoundError(f"No result files found in {results_dir}")
    return files[0]


def build_html_report(bundle, result_file: Path | None = None) -> Path:
    result_file = resolve_result_file(bundle, result_file) if result_file else latest_result_file(bundle)
    with result_file.open("r", encoding="utf-8") as handle:
        data = json.load(handle)

    reports_dir = bundle.root / "projects" / bundle.project / "reports"
    reports_dir.mkdir(parents=True, exist_ok=True)
    generated_at = datetime.now().strftime("%Y%m%d%H%M%S")
    output = reports_dir / result_file.name.replace(".results.json", f".{generated_at}.report.html")
    report_json = _safe_script_json(data)
    fallback_summary = _fallback_summary(data)
    fallback_cases = "\n".join(_fallback_case(item) for item in data.get("results", []))

    html_text = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>apiAT++ Report - {html.escape(data.get('runId', 'Run'))}</title>
  <style>{_css()}</style>
</head>
<body>
  <header class="hero">
    <div>
      <div class="brand"><span class="brand-mark">++</span><span>apiAT++</span></div>
      <p class="subtitle">API Automation Framework</p>
    </div>
    <div class="run-meta">
      <span>Run <strong>{html.escape(data.get('runId', ''))}</strong></span>
      <span>Project <strong>{html.escape(data.get('project', ''))}</strong></span>
      <span>Environment <strong>{html.escape(data.get('environment', ''))}</strong></span>
    </div>
  </header>
  <main>
    <section class="summary" id="summary">{fallback_summary}</section>
    <section class="toolbar" aria-label="Report filters">
      <input id="searchInput" type="search" placeholder="Search case ID, title, module, result">
      <select id="moduleFilter"><option value="">All Modules</option></select>
      <select id="resultFilter"><option value="">All Results</option></select>
      <select id="severityFilter"><option value="">All Severities</option></select>
      <button id="clearFilters" type="button">Clear Filters</button>
    </section>
    <section class="case-count" id="caseCount">Showing {len(data.get("results", []))} of {len(data.get("results", []))} test cases</section>
    <section class="cases" id="cases">{fallback_cases}</section>
  </main>
  <footer class="parent-brand">
    <span class="improve-mark">I</span>
    <span>Solution By © IMprove Software Labs</span>
  </footer>
  <script id="report-data" type="application/json">{report_json}</script>
  <script>{_js()}</script>
</body>
</html>"""
    output.write_text(html_text, encoding="utf-8")
    return output


def _safe_script_json(data: dict) -> str:
    return (
        json.dumps(data, default=str)
        .replace("<", "\\u003c")
        .replace(">", "\\u003e")
        .replace("&", "\\u0026")
        .replace("</script", "<\\/script")
    )


def _fallback_summary(data: dict) -> str:
    summary = data.get("summary", {})
    return "".join(
        _fallback_tile(label, summary.get(key, 0))
        for label, key in [
            ("Total", "total"),
            ("Passed", "passed"),
            ("Manual Checks", "passedWithManualChecks"),
            ("Failed", "failed"),
            ("Dry Run", "dryRun"),
        ]
    )


def _fallback_tile(label: str, value) -> str:
    return f'<button class="tile" type="button" disabled><span>{html.escape(label)}</span><b>{html.escape(str(value))}</b></button>'


def _fallback_case(item: dict) -> str:
    result = html.escape(str(item.get("result", "")))
    checks = html.escape(json.dumps(item.get("checks", []), indent=2, default=str))
    request_message = html.escape(json.dumps(item.get("requestMessage"), indent=2, default=str))
    expected_response = html.escape(json.dumps(item.get("expectedResponse"), indent=2, default=str))
    actual_response = html.escape(json.dumps(item.get("actualResponse"), indent=2, default=str))
    db_expectations = item.get("dbExpectation") or []
    db_panel = ""
    if db_expectations:
        db_items = "".join(f"<li>{html.escape(str(value))}</li>" for value in db_expectations)
        db_panel = f'<section class="panel"><h3>DB Expectations</h3><div class="panel-body"><ul class="list">{db_items}</ul></div></section>'
    return f"""
    <article class="case-card">
      <button class="case-row" type="button" onclick="this.closest('.case-card').classList.toggle('open')">
        <span class="case-id-wrap"><span class="case-id">{html.escape(str(item.get('caseId', '')))}</span><span class="copy-case" title="Copy case ID">{_copy_icon_svg()}</span></span>
        <span class="module">{html.escape(str(item.get('module', '')))}</span>
        <span class="title">{html.escape(str(item.get('title', '')))}</span>
        <span class="severity">{html.escape(str(item.get('severity', '')))}</span>
        <span><span class="badge {result}">{result.replace('_', ' ')}</span></span>
        <span class="duration">{html.escape(str(item.get('actualResponse', {}).get('elapsedMs', '')))} ms</span>
      </button>
      <div class="case-detail">
        <div class="detail-grid">
          <section class="panel"><h3>Assertions</h3><div class="panel-body"><pre>{checks}</pre></div></section>
          <section class="panel"><h3>Expected Response</h3><div class="panel-body"><pre>{expected_response}</pre></div></section>
          <section class="panel"><h3>Actual Response</h3><div class="panel-body"><pre>{actual_response}</pre></div></section>
          <section class="panel span-2"><h3>Request Message</h3><div class="panel-body"><pre>{request_message}</pre></div></section>
          {db_panel}
        </div>
      </div>
    </article>"""


def resolve_result_file(bundle, result_file: Path) -> Path:
    if result_file.exists():
        return result_file
    results_dir = bundle.root / "projects" / bundle.project / "results"
    candidate = results_dir / result_file.name
    if candidate.exists():
        return candidate
    if result_file.suffix == "":
        candidate = results_dir / f"{result_file.name}.json"
        if candidate.exists():
            return candidate
        candidate = results_dir / f"{result_file.name}.results.json"
        if candidate.exists():
            return candidate
    raise FileNotFoundError(
        f"Result file not found: {result_file}. Also checked {results_dir}."
    )


def _copy_icon_svg() -> str:
    return (
        '<svg aria-hidden="true" viewBox="0 0 24 24" width="15" height="15" '
        'fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
        'stroke-linejoin="round"><rect x="9" y="9" width="11" height="11" rx="2"></rect>'
        '<path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"></path></svg>'
    )


def _css() -> str:
    return """
:root {
  --bg: #f7f8fa;
  --surface: #eef2ff;
  --ink: #111827;
  --muted: #6b7280;
  --line: #e5e7eb;
  --pass: #15803d;
  --pass-bg: #dcfce7;
  --fail: #b91c1c;
  --fail-bg: #fee2e2;
  --manual: #92400e;
  --manual-bg: #fef3c7;
  --skip: #475569;
  --skip-bg: #e2e8f0;
  --accent: #4f46e5;
}
* { box-sizing: border-box; }
html { min-height: 100%; }
body { min-height: 100vh; margin: 0; display: flex; flex-direction: column; font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; color: var(--ink); background: var(--bg); }
.hero { display: flex; justify-content: space-between; gap: 24px; align-items: flex-start; padding: 28px 34px; background: linear-gradient(135deg, var(--surface), #fff); border-bottom: 1px solid var(--line); }
.brand { display: flex; align-items: center; gap: 12px; font-size: 28px; font-weight: 800; letter-spacing: -0.02em; }
.brand-mark { display: inline-grid; place-items: center; width: 42px; height: 42px; border-radius: 12px; background: var(--accent); color: #fff; font-size: 17px; font-weight: 800; }
.subtitle { margin: 8px 0 0 54px; color: var(--muted); font-size: 14px; }
.run-meta { display: grid; gap: 6px; min-width: 280px; color: var(--muted); font-size: 13px; text-align: right; }
.run-meta strong { color: var(--ink); }
main { flex: 1; padding: 24px 34px 34px; }
.summary { display: grid; grid-template-columns: repeat(5, minmax(130px, 1fr)); gap: 14px; margin-bottom: 18px; }
.tile { min-height: auto; text-align: left; background: #fff; border: 1px solid var(--line); border-radius: 14px; padding: 16px; box-shadow: 0 12px 32px rgba(17, 24, 39, 0.06); transition: transform .16s ease, border-color .16s ease, box-shadow .16s ease; }
.tile:not(:disabled):hover { transform: translateY(-1px); border-color: var(--accent); box-shadow: 0 16px 38px rgba(17, 24, 39, 0.08); }
.tile.active { border-color: var(--accent); box-shadow: 0 0 0 2px rgba(79, 70, 229, 0.18), 0 16px 38px rgba(17, 24, 39, 0.08); }
.tile:disabled { cursor: default; }
.tile span { color: var(--muted); font-size: 12px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.06em; }
.tile b { display: block; margin-top: 8px; font-size: 26px; }
.toolbar { display: grid; grid-template-columns: minmax(240px, 1fr) 180px 180px 180px auto; gap: 10px; align-items: center; background: #fff; border: 1px solid var(--line); border-radius: 14px; padding: 12px; margin-bottom: 12px; }
input, select, button { min-height: 40px; border: 1px solid var(--line); border-radius: 10px; padding: 8px 11px; background: #fff; color: var(--ink); font: inherit; }
input:focus, select:focus, button:focus { outline: 2px solid var(--accent); outline-offset: 1px; }
button { cursor: pointer; font-weight: 700; }
.case-count { color: var(--muted); font-size: 13px; margin: 14px 2px; }
.cases { display: grid; gap: 12px; }
.case-card { background: #fff; border: 1px solid var(--line); border-radius: 14px; overflow: hidden; box-shadow: 0 10px 26px rgba(17, 24, 39, 0.05); }
.case-row { width: 100%; display: grid; grid-template-columns: 185px 120px minmax(260px, 1fr) 110px 170px 90px; gap: 14px; align-items: center; border: 0; border-radius: 0; background: #fff; text-align: left; padding: 15px 16px; }
.case-row:hover { background: var(--surface); }
.case-id-wrap { display: inline-flex; align-items: center; gap: 7px; min-width: 0; white-space: nowrap; }
.case-id { min-width: 0; overflow: hidden; text-overflow: ellipsis; font-weight: 800; color: var(--accent); }
.copy-case { flex: 0 0 26px; display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border: 1px solid transparent; border-radius: 8px; color: var(--muted); background: transparent; line-height: 1; }
.copy-case:hover { border-color: var(--line); color: var(--accent); background: #fff; }
.copy-case.copied { color: var(--pass); background: var(--pass-bg); }
.module, .severity { color: var(--muted); font-weight: 700; }
.title { font-weight: 750; }
.duration { color: var(--muted); text-align: right; }
.badge { display: inline-flex; justify-content: center; border-radius: 999px; padding: 6px 10px; font-size: 12px; font-weight: 800; text-transform: uppercase; letter-spacing: 0.03em; }
.passed { background: var(--pass-bg); color: var(--pass); }
.failed { background: var(--fail-bg); color: var(--fail); }
.passed_with_manual_checks { background: var(--manual-bg); color: var(--manual); }
.dry_run { background: var(--skip-bg); color: var(--skip); }
.case-detail { display: none; border-top: 1px solid var(--line); padding: 18px; }
.case-card.open .case-detail { display: block; }
.detail-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px; }
.span-2 { grid-column: 1 / -1; }
.panel { border: 1px solid var(--line); border-radius: 12px; background: #fff; overflow: hidden; }
.panel h3 { margin: 0; padding: 12px 14px; background: var(--surface); border-bottom: 1px solid var(--line); font-size: 14px; }
.panel-body { padding: 13px 14px; }
pre { margin: 0; white-space: pre-wrap; word-break: break-word; font-size: 12px; line-height: 1.5; max-height: 420px; overflow: auto; }
.assertions { display: grid; gap: 8px; }
.assertion { display: grid; grid-template-columns: 120px minmax(0, 1fr); gap: 10px; padding: 10px; border: 1px solid var(--line); border-radius: 10px; }
.assertion.failed { border-color: var(--fail-bg); background: #fff7f7; }
.assertion.passed { border-color: var(--pass-bg); background: #f8fff9; }
.assertion.manual { border-color: var(--manual-bg); background: #fffdf5; }
.message { color: var(--muted); margin-top: 4px; font-size: 12px; }
.list { margin: 0; padding-left: 18px; color: var(--muted); }
.parent-brand { display: flex; align-items: center; justify-content: center; gap: 6px; width: fit-content; margin: 0 auto 10px; color: var(--accent); font-size: 11px; font-weight: 600; letter-spacing: 0.02em; opacity: 0.78; padding: 2px 6px; }
.improve-mark { display: inline-grid; place-items: center; width: 15px; height: 15px; border-radius: 4px; background: var(--accent); color: #fff; font-weight: 800; font-size: 10px; }
@media (max-width: 1000px) {
  .hero, .case-row { grid-template-columns: 1fr; display: grid; }
  .summary, .toolbar, .detail-grid { grid-template-columns: 1fr; }
  .run-meta { text-align: left; }
}
"""


def _js() -> str:
    return r"""
const report = JSON.parse(document.getElementById('report-data').textContent);
const state = { search: '', module: '', result: '', severity: '' };
const byId = id => document.getElementById(id);
const escapeHtml = value => String(value ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const pretty = value => escapeHtml(JSON.stringify(value ?? null, null, 2));

function unique(values) { return [...new Set(values.filter(Boolean))].sort(); }
function norm(value) { return String(value ?? '').toLowerCase(); }
function resultLabel(value) { return String(value || '').replaceAll('_', ' '); }

function renderSummary(items) {
  const counts = {
    total: items.length,
    passed: items.filter(x => x.result === 'passed').length,
    passed_with_manual_checks: items.filter(x => x.result === 'passed_with_manual_checks').length,
    failed: items.filter(x => x.result === 'failed').length,
    dry_run: items.filter(x => x.result === 'dry_run').length
  };
  byId('summary').innerHTML = [
    tile('Total', counts.total, ''),
    tile('Passed', counts.passed, 'passed'),
    tile('Manual Checks', counts.passed_with_manual_checks, 'passed_with_manual_checks'),
    tile('Failed', counts.failed, 'failed'),
    tile('Dry Run', counts.dry_run, 'dry_run')
  ].join('');
}

function tile(label, value, resultFilter) {
  const active = state.result === resultFilter ? ' active' : '';
  return `<button class="tile${active}" type="button" data-result-filter="${escapeHtml(resultFilter)}"><span>${escapeHtml(label)}</span><b>${escapeHtml(value)}</b></button>`;
}

function populateFilters() {
  fillSelect('moduleFilter', unique(report.results.map(x => x.module)));
  fillSelect('resultFilter', unique(report.results.map(x => x.result)), resultLabel);
  fillSelect('severityFilter', unique(report.results.map(x => x.severity)));
}

function fillSelect(id, values, labeler = x => x) {
  const select = byId(id);
  const first = select.options[0];
  select.innerHTML = '';
  select.appendChild(first);
  values.forEach(value => {
    const option = document.createElement('option');
    option.value = value;
    option.textContent = labeler(value);
    select.appendChild(option);
  });
}

function filteredCases(includeResultFilter = true) {
  return report.results.filter(item => {
    const haystack = [item.caseId, item.module, item.title, item.description, item.result, item.severity].map(norm).join(' ');
    return (!state.search || haystack.includes(norm(state.search))) &&
      (!state.module || item.module === state.module) &&
      (!includeResultFilter || !state.result || item.result === state.result) &&
      (!state.severity || item.severity === state.severity);
  });
}

function renderCases() {
  const items = filteredCases(true);
  renderSummary(filteredCases(false));
  byId('caseCount').textContent = `Showing ${items.length} of ${report.results.length} test cases`;
  byId('cases').innerHTML = items.map(renderCase).join('');
}

function renderCase(item) {
  const response = item.actualResponse || {};
  const dbPanel = (item.dbExpectation || []).length ? panel('DB Expectations', listHtml(item.dbExpectation || []), 'span-2') : '';
  return `<article class="case-card">
    <button class="case-row" type="button" onclick="this.closest('.case-card').classList.toggle('open')">
      <span class="case-id-wrap"><span class="case-id">${escapeHtml(item.caseId)}</span><span class="copy-case" role="button" tabindex="0" title="Copy case ID" data-copy="${escapeHtml(item.caseId)}" onclick="copyCaseId(event, this)" onkeydown="copyCaseIdFromKey(event, this)">${copyIconSvg()}</span></span>
      <span class="module">${escapeHtml(item.module)}</span>
      <span class="title">${escapeHtml(item.title)}</span>
      <span class="severity">${escapeHtml(item.severity)}</span>
      <span><span class="badge ${escapeHtml(item.result)}">${escapeHtml(resultLabel(item.result))}</span></span>
      <span class="duration">${escapeHtml(response.elapsedMs ?? '')} ms</span>
    </button>
    <div class="case-detail">
      <div class="detail-grid">
        ${panel('Test Case', testCaseHtml(item))}
        ${panel('Assertions', assertionsHtml(item.checks || []))}
        ${panel('Expected Response', `<pre>${pretty(item.expectedResponse)}</pre>`)}
        ${panel('Actual Response', `<pre>${pretty(item.actualResponse)}</pre>`)}
        ${panel('Request Message', `<pre>${pretty(item.requestMessage)}</pre>`, 'span-2')}
        ${dbPanel}
      </div>
    </div>
  </article>`;
}

function panel(title, content, extraClass = '') {
  return `<section class="panel ${escapeHtml(extraClass)}"><h3>${escapeHtml(title)}</h3><div class="panel-body">${content}</div></section>`;
}

function testCaseHtml(item) {
  return `<p>${escapeHtml(item.description || '')}</p><h4>Preconditions</h4>${listHtml(item.precondition || [])}${item.failureReason ? `<h4>Failure</h4><p class="message">${escapeHtml(item.failureReason)}</p>` : ''}`;
}

function listHtml(items) {
  if (!items.length) return '<p class="message">None captured.</p>';
  return `<ul class="list">${items.map(x => `<li>${escapeHtml(x)}</li>`).join('')}</ul>`;
}

function assertionsHtml(checks) {
  if (!checks.length) return '<p class="message">No assertions captured.</p>';
  return `<div class="assertions">${checks.map(check => `<div class="assertion ${escapeHtml(check.status)}">
    <span class="badge ${escapeHtml(check.status === 'manual' ? 'passed_with_manual_checks' : check.status)}">${escapeHtml(check.status)}</span>
    <div><strong>${escapeHtml(check.check)}</strong>${check.message ? `<div class="message">${escapeHtml(check.message)}</div>` : ''}</div>
  </div>`).join('')}</div>`;
}

function bind() {
  byId('searchInput').addEventListener('input', event => { state.search = event.target.value; renderCases(); });
  byId('moduleFilter').addEventListener('change', event => { state.module = event.target.value; renderCases(); });
  byId('resultFilter').addEventListener('change', event => { state.result = event.target.value; renderCases(); });
  byId('severityFilter').addEventListener('change', event => { state.severity = event.target.value; renderCases(); });
  byId('summary').addEventListener('click', event => {
    const tile = event.target.closest('[data-result-filter]');
    if (!tile) return;
    const nextFilter = tile.dataset.resultFilter || '';
    state.result = state.result === nextFilter ? '' : nextFilter;
    byId('resultFilter').value = state.result;
    renderCases();
  });
  byId('clearFilters').addEventListener('click', () => {
    state.search = state.module = state.result = state.severity = '';
    ['searchInput', 'moduleFilter', 'resultFilter', 'severityFilter'].forEach(id => byId(id).value = '');
    renderCases();
  });
}

function copyCaseId(event, element) {
  event.stopPropagation();
  const value = element.dataset.copy || '';
  const done = () => {
    element.classList.add('copied');
    setTimeout(() => { element.classList.remove('copied'); }, 900);
  };
  if (navigator.clipboard && window.isSecureContext) {
    navigator.clipboard.writeText(value).then(done).catch(() => fallbackCopy(value, done));
  } else {
    fallbackCopy(value, done);
  }
}

function fallbackCopy(value, callback) {
  const textarea = document.createElement('textarea');
  textarea.value = value;
  textarea.setAttribute('readonly', '');
  textarea.style.position = 'fixed';
  textarea.style.left = '-999px';
  document.body.appendChild(textarea);
  textarea.select();
  document.execCommand('copy');
  textarea.remove();
  callback();
}

function copyCaseIdFromKey(event, element) {
  if (event.key !== 'Enter' && event.key !== ' ') return;
  event.preventDefault();
  copyCaseId(event, element);
}

function copyIconSvg() {
  return `<svg aria-hidden="true" viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="9" y="9" width="11" height="11" rx="2"></rect><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"></path></svg>`;
}

populateFilters();
bind();
renderCases();
"""
