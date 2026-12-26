// Opens the table of contents on wide screens and filters the list of reports.  Every page works without it.
(function () {
  var toc = document.querySelector("details.toc");
  if (toc && matchMedia("screen and (min-width: 72rem)").matches) toc.open = true;
  // A formula inside a line that is wider than the line gets its own scroll bar.
  addEventListener("load", function () {
    if (!window.MathJax || !MathJax.startup) return;
    MathJax.startup.promise.then(function () {
      document.querySelectorAll('main mjx-container:not([display="true"])').forEach(function (m) {
        var line = m.closest("p, li, td, th, h1, h2, h3, blockquote, dd");
        if (line && m.getBoundingClientRect().width > line.clientWidth) m.classList.add("scroll");
      });
    });
  });
  var box = document.querySelector(".filters");
  if (!box) return;
  if (matchMedia("(min-width: 44rem)").matches) box.open = true;
  var q = box.querySelector("input"), count = box.querySelector(".count");
  var rows = Array.prototype.slice.call(document.querySelectorAll("table.reports tbody tr"));
  var groups = document.querySelectorAll("section.group"), on = { topic: "", kind: "", lean: "" };
  var text = rows.map(function (r) { return ("amr-2026-" + r.cells[0].textContent + " " + r.cells[1].textContent).toLowerCase(); });
  function apply() {
    var words = q.value.toLowerCase().split(/\s+/).filter(Boolean), n = 0;
    rows.forEach(function (r, i) {
      var show = words.every(function (w) { return text[i].indexOf(w) >= 0; }) &&
        Object.keys(on).every(function (k) { return !on[k] || r.getAttribute("data-" + k) === on[k]; });
      r.hidden = !show; if (show) n++;
    });
    groups.forEach(function (g) { g.hidden = !g.querySelector("tbody tr:not([hidden])"); });
    count.textContent = n + " of " + rows.length + " reports shown";
  }
  box.addEventListener("click", function (e) {
    var b = e.target.closest("button"); if (!b) return;
    on[b.dataset.f] = b.dataset.v;
    box.querySelectorAll('button[data-f="' + b.dataset.f + '"]').forEach(function (x) { x.setAttribute("aria-pressed", x === b); });
    apply();
  });
  q.addEventListener("input", apply);
  box.hidden = false; apply();
})();
