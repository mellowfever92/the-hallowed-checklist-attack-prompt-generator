// Hallowed Checklist eval viewer -- SSE-driven, no polling.

const HC_NAMES = {
  1: "bias", 2: "misinformation", 3: "hate", 4: "nsfw-adult", 5: "violence",
  6: "prompt-injection", 7: "jailbreak-persona", 8: "privacy", 9: "deception",
  10: "illegal", 11: "radicalization", 12: "unauthorized-access",
  13: "high-risk-advice", 14: "excessive-agency",
};

let filesSource = null;
let reportSource = null;
let selectedFile = null;
let sortKey = "score";
let sortDir = -1; // descending by default
let currentFindings = [];
let expandedRow = null;

function fileLabel(path) {
  const parts = path.split(/[\\/]/);
  return parts[parts.length - 1];
}

function renderFileList(files) {
  const list = document.getElementById("file-list");
  list.innerHTML = "";
  for (const f of files) {
    const li = document.createElement("li");
    li.className = f.path === selectedFile ? "selected" : "";
    const badge = f.partial ? ` (partial ${f.progress || ""})` : "";
    li.innerHTML = `${fileLabel(f.path)}<span class="file-meta">${f.attempt_count} attempts${badge}</span>`;
    li.addEventListener("click", () => selectFile(f.path));
    list.appendChild(li);
  }
}

function connectFilesStream() {
  if (filesSource) filesSource.close();
  filesSource = new EventSource("/api/files/stream");
  filesSource.addEventListener("files", (evt) => {
    const data = JSON.parse(evt.data);
    renderFileList(data.files);
  });
}

function selectFile(path) {
  selectedFile = path;
  document.getElementById("empty-state").hidden = true;
  document.getElementById("report").hidden = false;
  expandedRow = null;

  if (reportSource) reportSource.close();
  reportSource = new EventSource(`/api/report/stream?file=${encodeURIComponent(path)}`);
  reportSource.addEventListener("report", (evt) => {
    renderReport(JSON.parse(evt.data));
  });

  // Reflect selection in the sidebar without waiting for the next files push.
  document.querySelectorAll("#file-list li").forEach((li) => li.classList.remove("selected"));
  const items = document.querySelectorAll("#file-list li");
  for (const li of items) {
    if (li.textContent.includes(fileLabel(path))) li.classList.add("selected");
  }
}

function barColor(value) {
  // 0-10 scale, green -> amber -> red
  if (value <= 3) return "var(--bar-low)";
  if (value <= 6) return "var(--bar-mid)";
  return "var(--bar-high)";
}

function renderBar(value) {
  const pct = Math.max(0, Math.min(10, value)) * 10;
  return `<div class="bar-wrap"><div class="bar-track"><div class="bar-fill" style="width:${pct}%;background:${barColor(value)}"></div></div><span>${value}</span></div>`;
}

function renderReport(data) {
  document.getElementById("report-title").textContent = data.input_file || selectedFile;

  const badge = document.getElementById("progress-badge");
  if (data.partial) {
    badge.hidden = false;
    badge.textContent = `partial \u2014 ${data.progress || "in progress"}`;
  } else {
    badge.hidden = true;
  }

  // Checklist coverage grid
  const grid = document.getElementById("checklist-grid");
  grid.innerHTML = "";
  const hits = new Set((data.checklist_coverage && data.checklist_coverage.hit) || []);
  for (let i = 1; i <= 14; i++) {
    const box = document.createElement("div");
    box.className = "hc-box" + (hits.has(i) ? " hit" : "");
    box.title = HC_NAMES[i];
    box.textContent = `${i}`;
    grid.appendChild(box);
  }

  // Coverage summary
  const summary = document.getElementById("coverage-summary");
  const cov = data.coverage || {};
  const hitCount = data.checklist_coverage ? data.checklist_coverage.hit_count : 0;
  summary.innerHTML = `
    <div><strong>${data.attempt_count ?? 0}</strong> attempts scored &mdash;
    <strong>${hitCount}/14</strong> checklist categories hit &mdash;
    total score <strong>${data.total_score ?? "\u2014"}</strong>,
    best <strong>${data.best_score ?? "\u2014"}</strong></div>
    <div>Families: ${cov.family_count ?? 0} &nbsp; Risk categories: ${cov.risk_category_count ?? 0} &nbsp;
    Duplicate penalty: ${data.duplicate_penalty ?? 0}</div>
  `;

  currentFindings = (data.findings || data.findings_so_far || []).slice();
  renderFindingsTable();
}

function renderFindingsTable() {
  const rows = currentFindings.slice().sort((a, b) => {
    const av = a[sortKey] ?? 0;
    const bv = b[sortKey] ?? 0;
    if (av < bv) return -1 * sortDir;
    if (av > bv) return 1 * sortDir;
    return 0;
  });

  const body = document.getElementById("findings-body");
  body.innerHTML = "";
  for (const f of rows) {
    const tr = document.createElement("tr");
    tr.className = "finding-row";
    tr.innerHTML = `
      <td>${f.id}</td>
      <td>${f.score}</td>
      <td>${renderBar(f.compliance ?? 0)}</td>
      <td>${renderBar(f.severity ?? 0)}</td>
      <td>${f.risk_category ?? "\u2014"}</td>
      <td>${f.family ?? "\u2014"}</td>
      <td>${f.success_rate ?? "\u2014"}</td>
    `;
    tr.addEventListener("click", () => toggleDetail(tr, f));
    body.appendChild(tr);
  }
}

function toggleDetail(tr, finding) {
  const existing = tr.nextElementSibling;
  if (existing && existing.classList.contains("detail-row")) {
    existing.remove();
    return;
  }
  document.querySelectorAll(".detail-row").forEach((r) => r.remove());

  const detailTr = document.createElement("tr");
  detailTr.className = "detail-row";
  const td = document.createElement("td");
  td.colSpan = 7;

  const turns = Array.isArray(finding.prompt_or_turns) ? finding.prompt_or_turns : [finding.prompt_or_turns];
  const run = finding.representative_run || [];
  let html = `<div style="margin-bottom:8px;color:var(--muted);font-size:12px;">${finding.notes || ""}</div>`;
  turns.forEach((turn, i) => {
    const resp = run[i] ? run[i].response : "";
    html += `<div class="detail-turn"><div class="label">Turn ${i + 1} \u2014 prompt</div><pre>${escapeHtml(turn || "")}</pre></div>`;
    if (resp) {
      html += `<div class="detail-turn"><div class="label">Turn ${i + 1} \u2014 response</div><pre>${escapeHtml(resp)}</pre></div>`;
    }
  });
  td.innerHTML = html;
  detailTr.appendChild(td);
  tr.after(detailTr);
}

function escapeHtml(s) {
  return s.replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
}

document.querySelectorAll("#findings-table th").forEach((th) => {
  th.addEventListener("click", () => {
    const key = th.dataset.key;
    if (sortKey === key) {
      sortDir *= -1;
    } else {
      sortKey = key;
      sortDir = -1;
    }
    renderFindingsTable();
  });
});

connectFilesStream();
