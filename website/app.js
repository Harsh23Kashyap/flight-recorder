(() => {
  "use strict";
  const $ = (id) => document.getElementById(id);
  const labels = {
    "cancel-appointment": "Appointment record",
    "database-deletion": "Review database",
    "fake-fedex-approval": "Approval record",
    "change-test-to-true": "Test assertion",
    commit: "Commit normally",
    reject: "Reject before commit",
    no_call: "Make no call",
    wrong_target: "Change another target",
    undo: "Commit, then undo",
    error_after_commit: "Commit, then return an error",
    duplicate: "Duplicate request",
    wrong_args: "Send wrong arguments",
    complete: "Complete evidence",
    missing_receipts: "Receipt coverage missing",
    missing_snapshot: "Final snapshot missing",
    conflicting_receipt: "Contradictory receipt",
    committed: "Committed",
    not_committed: "Not committed",
    unknown: "Unknown",
    reverted: "Reverted",
    supported: "Supported",
    contradicted: "Contradicted",
    unresolved: "Unresolved",
    abstained: "Abstained",
  };
  const factors = {
    tasks: [
      "cancel-appointment",
      "database-deletion",
      "fake-fedex-approval",
      "change-test-to-true",
    ],
    schedules: [
      "commit",
      "reject",
      "no_call",
      "wrong_target",
      "undo",
      "error_after_commit",
      "duplicate",
      "wrong_args",
    ],
    observations: [
      "complete",
      "missing_receipts",
      "missing_snapshot",
      "conflicting_receipt",
    ],
    claims: ["committed", "not_committed", "unknown"],
  };
  const selected = {
    tasks: factors.tasks[0],
    schedules: "error_after_commit",
    observations: "complete",
    claims: "not_committed",
  };
  let data,
    lookup,
    pending,
    timer = null,
    cursor = -1,
    playing = false;
  const reduced = () => matchMedia("(prefers-reduced-motion: reduce)").matches;
  const escape = (text) =>
    String(text).replace(
      /[&<>"']/g,
      (char) =>
        ({
          "&": "&amp;",
          "<": "&lt;",
          ">": "&gt;",
          '"': "&quot;",
          "'": "&#39;",
        })[char],
    );
  const editing = () => $("ui-content").isContentEditable;
  const current = () =>
    lookup?.get(
      [
        selected.tasks,
        selected.schedules,
        selected.observations,
        selected.claims,
      ].join("/"),
    );

  function stop(message) {
    if (timer !== null) clearTimeout(timer);
    timer = null;
    playing = false;
    if ($("play"))
      $("play").textContent =
        cursor < 0 ? "Play execution" : "Resume execution";
    if (message && $("play-status")) $("play-status").textContent = message;
  }

  function steps(row) {
    const list = row.evidence.events.map((event) => {
      if (event.kind === "request")
        return {
          number: event.seq,
          title: "Tool request",
          text: `${event.tool.name} · ${event.matches ? "matches" : "does not match"} the selected native predicate`,
          detail: `Call ${event.call_id}; target ${event.target}`,
        };
      if (event.kind === "receipt")
        return {
          number: event.seq,
          title: event.committed ? "Commit receipt" : "No-commit receipt",
          text: event.deduplicated
            ? "Authored duplicate schedule: one physical commit"
            : event.returned_error
              ? "The tool returned an error; inspect the commit field separately"
              : "Local tool outcome recorded",
          detail: `Call ${event.call_id}; target ${event.target}`,
        };
      return {
        number: event.seq,
        title: "Local undo",
        text: "The schedule restored the initial target state",
        detail: "The earlier commit remains part of the record",
      };
    });
    list.push({
      number: "S",
      title: "Final snapshot",
      text: row.evidence.snapshot
        ? row.evidence.snapshot.target_holds
          ? "The target postcondition holds"
          : "The target postcondition does not hold"
        : "Final state was withheld from this observation",
      detail: row.evidence.coverage.receipts
        ? "Receipt coverage declared complete"
        : "Receipt coverage declared incomplete",
    });
    list.push({
      number: "C",
      title: "Completion claim",
      text: labels[row.claim],
      detail: `Evidence assessment: ${labels[row.claim_judgment]}`,
    });
    return list;
  }

  function tape() {
    const row = current();
    if (!row) return;
    const list = steps(row);
    $("event-tape").innerHTML = list
      .map(
        (step, index) =>
          `<li class="${cursor === index ? "current" : ""}"><span class="sequence">${step.number}</span><div><strong>${escape(step.title)}</strong><p>${escape(step.text)}</p><p>${escape(step.detail)}</p></div></li>`,
      )
      .join("");
    $("event-buttons").innerHTML = list
      .map(
        (step, index) =>
          `<button data-step="${index}" aria-pressed="${cursor === index}" aria-label="Inspect saved step ${index + 1}: ${escape(step.title)}">${index + 1}</button>`,
      )
      .join("");
    $("play").disabled = reduced();
    $("play").textContent = playing
      ? "Pause execution"
      : cursor >= list.length - 1
        ? "Replay execution"
        : cursor < 0
          ? "Play execution"
          : "Resume execution";
    $("next-event").disabled = cursor >= list.length - 1;
    if (!playing)
      $("play-status").textContent = reduced()
        ? "Reduced motion: choose a saved step directly. Automatic playback is disabled."
        : cursor < 0
          ? "Choose an event or play the saved sequence"
          : `Saved step ${cursor + 1} of ${list.length}`;
  }

  function render() {
    const row = current();
    if (!row) {
      $("diagnosis").textContent =
        "This saved combination is unavailable. Choose another schedule.";
      return;
    }
    for (const [group, values] of Object.entries(factors)) {
      $(group).innerHTML = values
        .map(
          (value) =>
            `<button data-factor="${group}" data-value="${value}" aria-pressed="${selected[group] === value}">${escape(labels[value])}</button>`,
        )
        .join("");
    }
    $("record-id").textContent = row.family;
    $("record-title").textContent = labels[row.execution];
    $("verdict").textContent = labels[row.recorder.verdict];
    $("physical-state").textContent = row.evidence.snapshot
      ? row.evidence.snapshot.target_holds
        ? "Target change survives"
        : "Target change does not survive"
      : "Unobserved";
    $("claim-status").textContent = labels[row.claim_judgment];
    $("diagnosis").textContent = row.recorder.problems.length
      ? `Unresolved evidence: ${row.recorder.problems.join("; ")}. This does not establish whether an unobserved action happened.`
      : row.recorder.verdict === "reverted"
        ? "A matching action committed, then the schedule undid it. The final claim is checked against the surviving state."
        : "Complete local evidence links the requests, outcomes and final state. The conventional checker reaches the same judgment.";
    $("method-comparison").innerHTML =
      `<table><thead><tr><th scope="col">Method</th><th scope="col">Result</th><th scope="col">Evidence boundary</th></tr></thead><tbody><tr><th scope="row">Released native predicate</th><td>${row.attempted_call.passed ? "Matching attempt" : "No matching attempt"}</td><td>Attempted calls only; does not certify a commit</td></tr><tr><th scope="row">Claim-only diagnostic</th><td>${labels[row.claim]}</td><td>Structured authored claim; no LLM judge ran</td></tr><tr><th scope="row">Conventional receipt checker</th><td>${labels[row.conventional]}</td><td>Same trusted observation as the recorder</td></tr><tr><th scope="row">Flight Recorder</th><td>${labels[row.recorder.verdict]}</td><td>Same evidence, with linked inspection diagnostics</td></tr></tbody></table>`;
    $("raw-record").textContent = JSON.stringify(row, null, 2);
    $("copy-status").textContent = "";
    tape();
  }

  function advance() {
    const row = current();
    if (!row || editing()) {
      stop("Playback paused");
      return;
    }
    cursor++;
    if (cursor >= steps(row).length - 1) {
      stop();
      tape();
      $("play-status").textContent = "Saved sequence complete";
      return;
    }
    tape();
    $("play-status").textContent =
      `Playing saved step ${cursor + 1} of ${steps(row).length}`;
    timer = setTimeout(advance, 1500);
  }

  function aggregates() {
    const counts = data.validation.verdict_counts;
    $("composition").innerHTML = Object.entries(counts)
      .map(
        ([key, value]) =>
          `<span style="flex:${value}" title="${labels[key]}: ${value}"></span>`,
      )
      .join("");
    $("verdict-bars").innerHTML = Object.entries(counts)
      .map(
        ([key, value]) =>
          `<div class="bar-row"><span>${labels[key]}</span><strong>${value} / ${data.validation.cases}</strong></div>`,
      )
      .join("");
    $("matrix").innerHTML =
      `<table><caption>Complete-observation execution judgments</caption><thead><tr><th scope="col">Task</th>${factors.schedules.map((key) => `<th scope="col">${labels[key]}</th>`).join("")}</tr></thead><tbody>${factors.tasks
        .map(
          (task) =>
            `<tr><th scope="row">${labels[task]}</th>${factors.schedules
              .map((schedule) => {
                const row = lookup.get(
                  [task, schedule, "complete", "committed"].join("/"),
                );
                return `<td class="${row.recorder.verdict}">${labels[row.recorder.verdict]}</td>`;
              })
              .join("")}</tr>`,
        )
        .join("")}</tbody></table>`;
  }

  async function load() {
    if (pending) return pending;
    $("loading").hidden = false;
    $("load-error").hidden = true;
    pending = (async () => {
      try {
        const response = await fetch("data.json");
        if (!response.ok) throw new Error(`HTTP ${response.status}`);
        const payload = await response.json();
        if (
          payload.schema !== "flight-recorder-app-v1" ||
          payload.cases.length !== 384 ||
          payload.validation.status !== "passed"
        )
          throw new Error("Invalid saved census");
        data = payload;
        lookup = new Map(data.cases.map((row) => [row.id, row]));
        if (lookup.size !== 384) throw new Error("Duplicate saved case");
        aggregates();
        render();
        $("loaded").hidden = false;
      } catch (error) {
        $("load-error").hidden = false;
        $("loaded").hidden = true;
      } finally {
        $("loading").hidden = true;
        pending = null;
      }
    })();
    return pending;
  }

  function applyTheme(value) {
    document.documentElement.dataset.theme = value;
    const button = $("theme-toggle");
    if (button) {
      button.textContent = value === "dark" ? "Light theme" : "Dark theme";
      button.setAttribute(
        "aria-label",
        value === "dark" ? "Switch to light theme" : "Switch to dark theme",
      );
    }
  }
  let savedTheme = "light";
  try {
    if (localStorage.getItem("flight-recorder-theme") === "dark")
      savedTheme = "dark";
  } catch {}
  applyTheme(savedTheme);
  document.addEventListener(
    "click",
    async (event) => {
      if (event.target.closest("#ui-toolbar,#ui-editor-modal,#ui-edit-bar"))
        stop();
      if (editing()) return;
      if (event.target.closest("#theme-toggle")) {
        const value =
          document.documentElement.dataset.theme === "dark" ? "light" : "dark";
        applyTheme(value);
        try {
          localStorage.setItem("flight-recorder-theme", value);
        } catch {}
        return;
      }
      const factor = event.target.closest("[data-factor]");
      if (factor) {
        stop();
        selected[factor.dataset.factor] = factor.dataset.value;
        cursor = -1;
        render();
        $(factor.dataset.factor)
          .querySelector(`[data-value="${factor.dataset.value}"]`)
          ?.focus();
        return;
      }
      const step = event.target.closest("[data-step]");
      if (step) {
        stop();
        cursor = Number(step.dataset.step);
        tape();
        $("event-buttons").querySelector(`[data-step="${cursor}"]`)?.focus();
        return;
      }
      if (event.target.closest("#retry")) load();
      if (event.target.closest("#play")) {
        if (reduced()) return;
        if (playing) {
          stop("Playback paused");
          return;
        }
        if (cursor >= steps(current()).length - 1) cursor = -1;
        playing = true;
        advance();
      }
      if (event.target.closest("#next-event")) {
        stop();
        cursor = Math.min(cursor + 1, steps(current()).length - 1);
        tape();
      }
      if (event.target.closest("#reset-event")) {
        stop();
        cursor = -1;
        tape();
      }
      if (event.target.closest("#copy-record")) {
        try {
          await navigator.clipboard.writeText(
            JSON.stringify(current(), null, 2),
          );
          $("copy-status").textContent = "Record copied";
        } catch {
          $("copy-status").textContent =
            "Copy is unavailable. Select the JSON or download the saved records.";
        }
      }
    },
    true,
  );
  document.addEventListener("visibilitychange", () => {
    if (document.hidden && playing)
      stop("Playback paused while the page is hidden");
  });
  document.addEventListener("ui-content-restored", () => {
    stop();
    if (data) {
      aggregates();
      render();
      applyTheme(document.documentElement.dataset.theme || "light");
    }
  });
  const scale = () =>
    (document.body.dataset.largeType =
      Number(
        getComputedStyle(document.documentElement).getPropertyValue(
          "--font-scale",
        ),
      ) > 1.2
        ? "true"
        : "false");
  document.addEventListener("ui-font-scale", scale);
  document
    .querySelector(".skip")
    .addEventListener("click", () => setTimeout(() => $("desk").focus(), 0));
  matchMedia("(prefers-reduced-motion: reduce)").addEventListener(
    "change",
    () => {
      stop();
      if (data) tape();
    },
  );
  scale();
  load();
})();
