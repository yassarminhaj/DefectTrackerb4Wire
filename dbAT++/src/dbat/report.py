from __future__ import annotations

import json
import html
from dataclasses import asdict
from pathlib import Path

from dbat.models import DbatRun


def write_reports(run: DbatRun, output_root: Path) -> Path:
    report_dir = output_root / f"{run.project_name}_{run.started_at.replace(':', '').replace('-', '').replace('T', '_')}"
    report_dir.mkdir(parents=True, exist_ok=True)

    payload = {
        "projectName": run.project_name,
        "startedAt": run.started_at,
        "schemaPath": str(run.schema_path),
        "seedPath": str(run.seed_path) if run.seed_path else None,
        "storiesPath": str(run.stories_path) if run.stories_path else None,
        "configPath": str(run.config_path) if run.config_path else None,
        "dbUrl": run.db_url_masked,
        "summary": {
            "total": len(run.results),
            "passed": run.passed,
            "failed": run.failed,
        },
        "results": [asdict(result) for result in run.results],
    }

    (report_dir / "report.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")
    (report_dir / "report.md").write_text(_render_markdown(run), encoding="utf-8")
    (report_dir / "report.html").write_text(_render_html(payload), encoding="utf-8")
    return report_dir


def _render_markdown(run: DbatRun) -> str:
    lines = [
        f"# dbAT++ Report: {run.project_name}",
        "",
        f"- Started: `{run.started_at}`",
        f"- Schema: `{run.schema_path}`",
        f"- Seed: `{run.seed_path if run.seed_path else 'None'}`",
        f"- Stories: `{run.stories_path if run.stories_path else 'None'}`",
        f"- Config: `{run.config_path if run.config_path else 'None'}`",
        f"- Database: `{run.db_url_masked}`",
        "",
        "## Summary",
        "",
        f"- Total: {len(run.results)}",
        f"- Passed: {run.passed}",
        f"- Failed: {run.failed}",
        "",
        "## Results",
        "",
        "| Status | ID | Category | Name | Expected | Actual |",
        "|---|---|---|---|---|---|",
    ]

    for result in run.results:
        status = "PASS" if result.passed else "FAIL"
        lines.append(
            f"| {status} | `{result.test_id}` | {result.category} | {result.name} | `{result.expected}` | `{result.actual}` |"
        )
        if result.detail and not result.passed:
            lines.append(f"|  |  |  | Detail: {result.detail} |  |  |")

    lines.append("")
    return "\n".join(lines)


def _safe_script_json(data: dict) -> str:
    return (
        json.dumps(data, default=str)
        .replace("<", "\\u003c")
        .replace(">", "\\u003e")
        .replace("&", "\\u0026")
        .replace("</script", "<\\/script")
    )


def _render_html(payload: dict) -> str:
    report_json = _safe_script_json(payload)
    title = html.escape(payload.get("projectName", "Project"))
    started = html.escape(payload.get("startedAt", ""))
    schema = html.escape(payload.get("schemaPath", ""))
    database = html.escape(payload.get("dbUrl", ""))

    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>dbAT++ Report - {title}</title>
  <style>{_css()}</style>
</head>
<body>
  <header class="hero">
    <div>
      <div class="brand"><span class="brand-mark">db</span><span>dbAT++</span></div>
      <p class="subtitle">Database Acceptance Testing Framework</p>
    </div>
    <div class="run-meta">
      <span>Project <strong>{title}</strong></span>
      <span>Started <strong>{started}</strong></span>
      <span>Database <strong>{database}</strong></span>
    </div>
  </header>
  <main>
    <section class="source-strip">
      <span>Schema</span>
      <strong>{schema}</strong>
    </section>
    <section class="summary" id="summary"></section>
    <section class="toolbar" aria-label="Report filters">
      <input id="searchInput" type="search" placeholder="Search test ID, name, category, detail">
      <select id="categoryFilter"><option value="">All Categories</option></select>
      <select id="statusFilter"><option value="">All Results</option></select>
      <button id="clearFilters" type="button">Clear Filters</button>
    </section>
    <section class="case-count" id="caseCount"></section>
    <section class="cases" id="cases"></section>
  </main>
  <footer class="parent-brand">
    <span class="improve-mark">I</span>
    <span>Solution By © IMprove Software Labs</span>
  </footer>
  <script id="report-data" type="application/json">{report_json}</script>
  <script>{_js()}</script>
</body>
</html>"""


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
  --accent: #4f46e5;
}
* { box-sizing: border-box; }
html { min-height: 100%; }
body { min-height: 100vh; margin: 0; display: flex; flex-direction: column; font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; color: var(--ink); background: var(--bg); }
.hero { display: flex; justify-content: space-between; gap: 24px; align-items: flex-start; padding: 28px 34px; background: linear-gradient(135deg, var(--surface), #fff); border-bottom: 1px solid var(--line); }
.brand { display: flex; align-items: center; gap: 12px; font-size: 28px; font-weight: 800; letter-spacing: -0.02em; }
.brand-mark { display: inline-grid; place-items: center; width: 42px; height: 42px; border-radius: 12px; background: var(--accent); color: #fff; font-size: 17px; font-weight: 800; }
.subtitle { margin: 8px 0 0 54px; color: var(--muted); font-size: 14px; }
.run-meta { display: grid; gap: 6px; min-width: 320px; color: var(--muted); font-size: 13px; text-align: right; }
.run-meta strong { color: var(--ink); }
main { flex: 1; padding: 24px 34px 34px; }
.source-strip { display: flex; gap: 10px; align-items: center; margin-bottom: 18px; padding: 12px 14px; background: #fff; border: 1px solid var(--line); border-radius: 14px; color: var(--muted); font-size: 13px; overflow: hidden; }
.source-strip strong { color: var(--ink); overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.summary { display: grid; grid-template-columns: repeat(4, minmax(130px, 1fr)); gap: 14px; margin-bottom: 18px; }
.tile { min-height: auto; text-align: left; background: #fff; border: 1px solid var(--line); border-radius: 14px; padding: 16px; box-shadow: 0 12px 32px rgba(17, 24, 39, 0.06); transition: transform .16s ease, border-color .16s ease, box-shadow .16s ease; }
.tile:hover { transform: translateY(-1px); border-color: var(--accent); box-shadow: 0 16px 38px rgba(17, 24, 39, 0.08); }
.tile.active { border-color: var(--accent); box-shadow: 0 0 0 2px rgba(79, 70, 229, 0.18), 0 16px 38px rgba(17, 24, 39, 0.08); }
.tile span { color: var(--muted); font-size: 12px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.06em; }
.tile b { display: block; margin-top: 8px; font-size: 26px; }
.toolbar { display: grid; grid-template-columns: minmax(260px, 1fr) 200px 180px auto; gap: 10px; align-items: center; background: #fff; border: 1px solid var(--line); border-radius: 14px; padding: 12px; margin-bottom: 12px; }
input, select, button { min-height: 40px; border: 1px solid var(--line); border-radius: 10px; padding: 8px 11px; background: #fff; color: var(--ink); font: inherit; }
input:focus, select:focus, button:focus { outline: 2px solid var(--accent); outline-offset: 1px; }
button { cursor: pointer; font-weight: 700; }
.case-count { color: var(--muted); font-size: 13px; margin: 14px 2px; }
.cases { display: grid; gap: 12px; }
.case-card { background: #fff; border: 1px solid var(--line); border-radius: 14px; overflow: hidden; box-shadow: 0 10px 26px rgba(17, 24, 39, 0.05); }
.case-row { width: 100%; display: grid; grid-template-columns: 260px 130px minmax(260px, 1fr) 120px 120px; gap: 14px; align-items: center; border: 0; border-radius: 0; background: #fff; text-align: left; padding: 15px 16px; }
.case-row:hover { background: var(--surface); }
.case-id-wrap { display: inline-flex; align-items: center; gap: 7px; min-width: 0; white-space: nowrap; }
.case-id { min-width: 0; overflow: hidden; text-overflow: ellipsis; font-weight: 800; color: var(--accent); }
.copy-case { flex: 0 0 26px; display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border: 1px solid transparent; border-radius: 8px; color: var(--muted); background: transparent; line-height: 1; }
.copy-case:hover { border-color: var(--line); color: var(--accent); background: #fff; }
.copy-case.copied { color: var(--pass); background: var(--pass-bg); }
.category, .expected, .actual { color: var(--muted); font-weight: 700; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.name { font-weight: 750; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.badge { display: inline-flex; justify-content: center; border-radius: 999px; padding: 6px 10px; font-size: 12px; font-weight: 800; text-transform: uppercase; letter-spacing: 0.03em; }
.passed { background: var(--pass-bg); color: var(--pass); }
.failed { background: var(--fail-bg); color: var(--fail); }
.case-detail { display: none; border-top: 1px solid var(--line); padding: 18px; }
.case-card.open .case-detail { display: block; }
.detail-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px; }
.span-2 { grid-column: 1 / -1; }
.panel { border: 1px solid var(--line); border-radius: 12px; background: #fff; overflow: hidden; }
.panel h3 { margin: 0; padding: 12px 14px; background: var(--surface); border-bottom: 1px solid var(--line); font-size: 14px; }
.panel-body { padding: 13px 14px; }
pre { margin: 0; white-space: pre-wrap; word-break: break-word; font-size: 12px; line-height: 1.5; max-height: 420px; overflow: auto; }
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
const state = { search: '', category: '', status: '' };
const byId = id => document.getElementById(id);
const escapeHtml = value => String(value ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const pretty = value => escapeHtml(JSON.stringify(value ?? null, null, 2));
const norm = value => String(value ?? '').toLowerCase();
const unique = values => [...new Set(values.filter(Boolean))].sort();

function renderSummary(items) {
  const counts = {
    total: items.length,
    passed: items.filter(x => x.status === 'passed').length,
    failed: items.filter(x => x.status === 'failed').length,
    business: items.filter(x => x.category === 'business').length
  };
  byId('summary').innerHTML = [
    tile('Total', counts.total, ''),
    tile('Passed', counts.passed, 'passed'),
    tile('Failed', counts.failed, 'failed'),
    tile('Business Rules', counts.business, 'business')
  ].join('');
}

function tile(label, value, filter) {
  const isStatus = filter === 'passed' || filter === 'failed';
  const active = (isStatus && state.status === filter) || (!isStatus && state.category === filter) ? ' active' : '';
  return `<button class="tile${active}" type="button" data-filter="${escapeHtml(filter)}"><span>${escapeHtml(label)}</span><b>${escapeHtml(value)}</b></button>`;
}

function populateFilters() {
  fillSelect('categoryFilter', unique(report.results.map(x => x.category)));
  fillSelect('statusFilter', unique(report.results.map(x => x.status)));
}

function fillSelect(id, values) {
  const select = byId(id);
  const first = select.options[0];
  select.innerHTML = '';
  select.appendChild(first);
  values.forEach(value => {
    const option = document.createElement('option');
    option.value = value;
    option.textContent = value;
    select.appendChild(option);
  });
}

function filteredCases(includeTileStatus = true) {
  return report.results.filter(item => {
    const haystack = [item.test_id, item.name, item.category, item.status, item.detail, item.expected, item.actual].map(norm).join(' ');
    return (!state.search || haystack.includes(norm(state.search))) &&
      (!state.category || item.category === state.category) &&
      (!includeTileStatus || !state.status || item.status === state.status);
  });
}

function renderCases() {
  const items = filteredCases(true);
  renderSummary(filteredCases(false));
  byId('caseCount').textContent = `Showing ${items.length} of ${report.results.length} checks`;
  byId('cases').innerHTML = items.map(renderCase).join('');
}

function renderCase(item) {
  return `<article class="case-card">
    <button class="case-row" type="button" onclick="this.closest('.case-card').classList.toggle('open')">
      <span class="case-id-wrap"><span class="case-id">${escapeHtml(item.test_id)}</span><span class="copy-case" role="button" tabindex="0" title="Copy check ID" data-copy="${escapeHtml(item.test_id)}" onclick="copyCheckId(event, this)" onkeydown="copyCheckIdFromKey(event, this)">${copyIconSvg()}</span></span>
      <span class="category">${escapeHtml(item.category)}</span>
      <span class="name">${escapeHtml(item.name)}</span>
      <span><span class="badge ${escapeHtml(item.status)}">${escapeHtml(item.status)}</span></span>
      <span class="actual">${escapeHtml(item.actual)}</span>
    </button>
    <div class="case-detail">
      <div class="detail-grid">
        ${panel('Expected', `<pre>${pretty(item.expected)}</pre>`)}
        ${panel('Actual', `<pre>${pretty(item.actual)}</pre>`)}
        ${panel('Detail', `<pre>${escapeHtml(item.detail || 'No additional detail captured.')}</pre>`, 'span-2')}
      </div>
    </div>
  </article>`;
}

function panel(title, content, extraClass = '') {
  return `<section class="panel ${escapeHtml(extraClass)}"><h3>${escapeHtml(title)}</h3><div class="panel-body">${content}</div></section>`;
}

function bind() {
  byId('searchInput').addEventListener('input', event => { state.search = event.target.value; renderCases(); });
  byId('categoryFilter').addEventListener('change', event => { state.category = event.target.value; renderCases(); });
  byId('statusFilter').addEventListener('change', event => { state.status = event.target.value; renderCases(); });
  byId('summary').addEventListener('click', event => {
    const tile = event.target.closest('[data-filter]');
    if (!tile) return;
    const filter = tile.dataset.filter || '';
    if (filter === 'passed' || filter === 'failed') {
      state.status = state.status === filter ? '' : filter;
      byId('statusFilter').value = state.status;
    } else if (filter === 'business') {
      state.category = state.category === filter ? '' : filter;
      byId('categoryFilter').value = state.category;
    } else {
      state.status = '';
      state.category = '';
      byId('statusFilter').value = '';
      byId('categoryFilter').value = '';
    }
    renderCases();
  });
  byId('clearFilters').addEventListener('click', () => {
    state.search = state.category = state.status = '';
    ['searchInput', 'categoryFilter', 'statusFilter'].forEach(id => byId(id).value = '');
    renderCases();
  });
}

function copyCheckId(event, element) {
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

function copyCheckIdFromKey(event, element) {
  if (event.key !== 'Enter' && event.key !== ' ') return;
  event.preventDefault();
  copyCheckId(event, element);
}

function copyIconSvg() {
  return `<svg aria-hidden="true" viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="9" y="9" width="11" height="11" rx="2"></rect><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"></path></svg>`;
}

populateFilters();
bind();
renderCases();
"""
