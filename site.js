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
  // The list of reports
  var box = document.querySelector(".filters");
  if (!box) return;
  if (matchMedia("(min-width: 44rem)").matches) box.open = true;
  var q = box.querySelector("input"), count = box.querySelector(".count");
  var rows = Array.prototype.slice.call(document.querySelectorAll("table.reports tbody tr"));
  var groups = document.querySelectorAll("section.group"), on = { topic: "", kind: "", lean: "" };
  function fold(t) { return t.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase(); }      // Erdős is found by erdos
  var text = rows.map(function (r) { return fold("amr-" + r.cells[0].textContent + " " + r.cells[1].textContent); });
  // The summaries are loaded when the search box is first used.  Until then, or without them, number and title are searched.
  var summaries = [], folded = [], loading = false;
  function load() {
    if (loading) return;
    loading = true;
    fetch("summaries.json").then(function (a) { if (!a.ok) throw a.status; return a.json(); }).then(function (all) {
      summaries = rows.map(function (r) { return all[r.cells[0].textContent] || ""; });
      folded = summaries.map(fold);
      apply();
    }).catch(function () { loading = false; });
  }
  // The place in the summary where a word was found that the number and the title do not have.
  function excerpt(r, i, words) {
    var old = r.querySelector(".found"); if (old) old.remove();
    var w = words.filter(function (w) { return text[i].indexOf(w) < 0; })[0];
    if (r.hidden || !w) return;
    var at = folded[i].indexOf(w), s = summaries[i], p = document.createElement("span"), b = document.createElement("mark");
    if (folded[i].length !== s.length) return;
    var from = at > 50 ? s.indexOf(" ", at - 50) + 1 : 0, to = s.lastIndexOf(" ", at + w.length + 70);
    if (from > at) from = at;
    if (to < at + w.length || s.length - at - w.length < 70) to = s.length;
    b.textContent = s.slice(at, at + w.length);
    p.className = "found";
    p.append((from ? "… " : "") + s.slice(from, at), b, s.slice(at + w.length, to) + (to < s.length ? " …" : ""));
    r.cells[1].append(p);
  }
  function apply() {
    var words = fold(q.value).split(/\s+/).filter(Boolean), n = 0;
    rows.forEach(function (r, i) {
      var show = words.every(function (w) { return text[i].indexOf(w) >= 0 || (folded[i] || "").indexOf(w) >= 0; }) &&
        Object.keys(on).every(function (k) { return !on[k] || r.getAttribute("data-" + k) === on[k]; });
      r.hidden = !show; if (show) n++;
      excerpt(r, i, words);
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
  q.addEventListener("focus", load);
  q.addEventListener("input", function () { load(); apply(); });
  box.hidden = false; apply();
})();
