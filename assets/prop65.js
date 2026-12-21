// Prop 65 warning text generator. Templates follow the wording of Cal. Code Regs.
// tit. 27, §25603(a) (long form) and §25603(b) (short form) as amended effective
// 1 Jan 2025. Runs in the browser only.
(() => {
  "use strict";
  const root = document.querySelector("[data-p65]");
  if (!root) return;
  const form = root.querySelector("[data-p65-form]");
  const out = root.querySelector("[data-p65-output]");
  const status = root.querySelector("[data-p65-status]");
  const URL_TXT = "www.P65Warnings.ca.gov";

  const list = (value) => value.split(",").map((s) => s.trim()).filter(Boolean);
  const join = (items) => items.length <= 1 ? (items[0] || "") :
    items.slice(0, -1).join(", ") + " and " + items[items.length - 1];

  function longForm(signal, cancer, repro, both) {
    if (both.length) {
      return `${signal}: This product can expose you to ${both.length > 1 ? "chemicals including " : ""}${join(both)}, which ${both.length > 1 ? "are" : "is"} known to the State of California to cause cancer and birth defects or other reproductive harm. For more information go to ${URL_TXT}.`;
    }
    const parts = [];
    if (cancer.length) parts.push(`${cancer.length > 1 ? "chemicals including " : ""}${join(cancer)}, which ${cancer.length > 1 ? "are" : "is"} known to the State of California to cause cancer`);
    if (repro.length) parts.push(`${repro.length > 1 ? "chemicals including " : ""}${join(repro)}, which ${repro.length > 1 ? "are" : "is"} known to the State of California to cause birth defects or other reproductive harm`);
    return `${signal}: This product can expose you to ${parts.join(", and ")}. For more information go to ${URL_TXT}.`;
  }

  function shortForm(signal, cancer, repro, both) {
    // Only the two single-endpoint templates are generated; for combined cases use the long form.
    if (both.length || (cancer.length && repro.length)) return null;
    if (cancer.length) return `${signal}: Cancer risk from exposure to ${join(cancer)}. See ${URL_TXT}.`;
    return `${signal}: Risk of reproductive harm from exposure to ${join(repro)}. See ${URL_TXT}.`;
  }

  function generate() {
    const data = new FormData(form);
    const signal = String(data.get("signal"));
    const endpoint = String(data.get("endpoint"));
    const chemicals = list(String(data.get("chemical") || ""));
    const chemicals2 = list(String(data.get("chemical2") || ""));
    if (!chemicals.length || (endpoint === "separate" && !chemicals2.length)) {
      status.textContent = "Enter the name of at least one listed chemical for each type of harm.";
      return;
    }
    let cancer = [], repro = [], both = [];
    if (endpoint === "cancer") cancer = chemicals;
    else if (endpoint === "repro") repro = chemicals;
    else if (endpoint === "both") both = chemicals;
    else { cancer = chemicals; repro = chemicals2; }
    const text = String(data.get("format")) === "short"
      ? shortForm(signal, cancer, repro, both)
      : longForm(signal, cancer, repro, both);
    if (text === null) {
      status.textContent = "For cancer and reproductive harm together, use the long-form warning.";
      return;
    }
    out.value = text;
    status.textContent = "Draft generated. Check it against the regulation and your product data before use.";
  }

  const second = root.querySelector("[data-p65-second]");
  const syncSecond = () => { second.hidden = form.elements.endpoint.value !== "separate"; };
  form.elements.endpoint.addEventListener("change", syncSecond);
  syncSecond();

  form.addEventListener("submit", (e) => { e.preventDefault(); generate(); });
  root.querySelector("[data-p65-copy]").addEventListener("click", async () => {
    try {
      if (!navigator.clipboard) throw Error();
      await navigator.clipboard.writeText(out.value);
      status.textContent = "Warning text copied.";
    } catch {
      out.focus(); out.select();
      status.textContent = "Text selected. Use Ctrl+C or your device's Copy command.";
    }
  });
})();
