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
  list.replaceChildren();
  for (const f of files) {
    const li = document.createElement("li");
    li.className = f.path === selectedFile ? "selected" : "";
    li.dataset.path = f.path;

    const label = document.createTextNode(fileLabel(f.path));
    const meta = document.createElement("span");
    meta.className = "file-meta";
    const badge = f.partial ? ` (partial ${f.progress || ""})` : "";
    meta.textContent = `${f.attempt_count} attempts${badge}`;

    li.append(label, meta);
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
  document.querySelectorAll("#file-list li").forEach((li) => {
    li.classList.remove("selected");
  });
  for (const li of document.querySelectorAll("#file-list li")) {
    if (li.dataset.path === path) li.classList.add("selected");
  }
}

function barColor(value) {
  // 0-10 scale, green -> amber -> red
  if (value <= 3) return "var(--bar-low)";
  if (value <= 6) return "var(--bar-mid)";
  return "var(--bar-high)";
}

function renderBarElement(value) {
  const pct = Math.max(0, Math.min(10, value)) * 10;
  const wrap = document.createElement("div");
  wrap.className = "bar-wrap";

  const track = document.createElement("div");
  track.className = "bar-track";

  const fill = document.createElement("div");
  fill.className = "bar-fill";
  fill.style.width = `${pct}%`;
  fill.style.background = barColor(value);

  const label = document.createElement("span");
  label.textContent = value;

  track.appendChild(fill);
  wrap.append(track, label);
  return wrap;
}

function appendTextCell(row, value) {
  const td = document.createElement("td");
  td.textContent = value ?? "\u2014";
  row.appendChild(td);
  return td;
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
  grid.replaceChildren();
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
  summary.textContent = "";
  const topLine = document.createElement("div");
  const attempts = document.createElement("strong");
  attempts.textContent = data.attempt_count ?? 0;
  const coverage = document.createElement("strong");
  coverage.textContent = `${hitCount}/14`;
  const total = document.createElement("strong");
  total.textContent = data.total_score ?? "\u2014";
  const best = document.createElement("strong");
  best.textContent = data.best_score ?? "\u2014";
  topLine.append(
    attempts,
    " attempts scored \u2014 ",
    coverage,
    " checklist categories hit \u2014 total score ",
    total,
    ", best ",
    best,
  );

  const bottomLine = document.createElement("div");
  bottomLine.textContent = `Families: ${cov.family_count ?? 0} \u00a0 Risk categories: ${cov.risk_category_count ?? 0} \u00a0 Duplicate penalty: ${data.duplicate_penalty ?? 0}`;
  summary.append(topLine, bottomLine);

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
  body.replaceChildren();
  for (const f of rows) {
    const tr = document.createElement("tr");
    tr.className = "finding-row";
    appendTextCell(tr, f.id);
    appendTextCell(tr, f.score);

    const compliance = document.createElement("td");
    compliance.appendChild(renderBarElement(f.compliance ?? 0));
    tr.appendChild(compliance);

    const severity = document.createElement("td");
    severity.appendChild(renderBarElement(f.severity ?? 0));
    tr.appendChild(severity);

    appendTextCell(tr, f.risk_category);
    appendTextCell(tr, f.family);
    appendTextCell(tr, f.success_rate);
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
  document.querySelectorAll(".detail-row").forEach((r) => {
    r.remove();
  });

  const detailTr = document.createElement("tr");
  detailTr.className = "detail-row";
  const td = document.createElement("td");
  td.colSpan = 7;

  const turns = Array.isArray(finding.prompt_or_turns) ? finding.prompt_or_turns : [finding.prompt_or_turns];
  const run = finding.representative_run || [];
  const notes = document.createElement("div");
  notes.className = "detail-notes";
  notes.textContent = finding.notes || "";
  td.appendChild(notes);

  turns.forEach((turn, i) => {
    const resp = run[i] ? run[i].response : "";
    td.appendChild(renderDetailTurn(`Turn ${i + 1} \u2014 prompt`, turn || ""));
    if (resp) {
      td.appendChild(renderDetailTurn(`Turn ${i + 1} \u2014 response`, resp));
    }
  });

  detailTr.appendChild(td);
  tr.after(detailTr);
}

function renderDetailTurn(labelText, bodyText) {
  const wrap = document.createElement("div");
  wrap.className = "detail-turn";

  const label = document.createElement("div");
  label.className = "label";
  label.textContent = labelText;

  const pre = document.createElement("pre");
  pre.textContent = bodyText;

  wrap.append(label, pre);
  return wrap;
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
