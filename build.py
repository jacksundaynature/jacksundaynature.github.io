#!/usr/bin/env python3
"""Build the site: fetch each source repository at the commit pinned in sources.json,
turn the Markdown papers into HTML pages with pandoc, and render the hand-written pages
in content/.  Standard library only.
Usage: python3 build.py OUT [--src DIR] [--no-pandoc] [--pdf [--pdf-cache DIR]]

--src DIR         use DIR/<project> as an existing clone (with its history) instead of fetching
--no-pandoc       run every step except pandoc (checks links and the ledger names)
--pdf             also print every report to a PDF file (needs google-chrome and pdftotext)
--pdf-cache DIR   keep the PDF files in DIR and print only the reports whose printed page has changed
"""
import hashlib, html, json, os, re, shutil, subprocess, sys, tempfile, time, unicodedata
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urljoin

HERE = os.path.dirname(os.path.abspath(__file__))
CFG = json.load(open(os.path.join(HERE, "sources.json"), encoding="utf-8"))


def fetch(repo, commit, dest):
    os.makedirs(dest)
    run = lambda *a: subprocess.run(["git", "-C", dest] + list(a), check=True)
    run("init", "-q")
    run("remote", "add", "origin", "https://github.com/%s.git" % repo)
    run("fetch", "-q", "--filter=blob:none", "origin", commit)      # the history, for last_changes(); files only as needed
    run("checkout", "-q", "FETCH_HEAD")


def last_changes(repo_dir, commit):
    """{file or directory: the last commit, up to the pinned one, that changed it}.  The file or directory is the same at
    both commits, so a page can name the older one, and it stays as it is when other reports are added."""
    log = subprocess.run(["git", "-C", repo_dir, "-c", "core.quotePath=false", "log", "-m", "--first-parent", "--no-renames",
                          "--format=commit %H", "--name-only", commit], check=True, stdout=subprocess.PIPE).stdout.decode("utf-8")
    found, now = {}, None
    for line in log.split("\n"):
        if re.fullmatch(r"commit [0-9a-f]{40}", line):
            now = line[7:]
        while line and line != "commit " + now and line not in found:
            found[line] = now
            line = os.path.dirname(line)
    return found


def old_form(text):
    """The formulas as they were before discrete-notes/tools/formulas.py: \\operatorname{name}, < and not <{} before a letter, and no zero width space after a formula, and \\tag{1} for the number of a formula."""
    text = re.sub(r"\\mathop\{\\mathrm\{([A-Za-z]+)\}\}\\nolimits(?:\{\}(?=[A-Za-z]))?", r"\\operatorname{\1}", text)
    text = re.sub(r"<\{\}(?=[A-Za-z])", "<", text)
    text = re.sub(r"\\qquad\\text\{\(([^{}]*)\)\}(?=\n[ >]*```)", r"\\tag{\1}", text)
    return re.sub(r"\$`([^`$]+)`\$(?:&#8203;)?", r"$\1$", text)


def math_fences(text):
    """```math fences -> $$ displays, and $`...`$ -> $...$ (pandoc reads these with tex_math_dollars).
    A fence inside a quotation keeps its "> " marks, on the added lines too."""
    out, inside = [], False
    for line in text.split("\n"):
        quote, rest = re.match(r"((?:\s*>)*\s*)(.*)", line).groups()
        q = quote if ">" in quote else ""
        blank = q.rstrip()
        s = rest.strip()
        if not inside and s == "```math":
            inside = True
            out += [blank, q + "$$"]
        elif inside and s == "```":
            inside = False
            out += [q + "$$", blank]
        else:
            out.append(line if inside else re.sub(r"\$`([^`$]+)`\$", r"$\1$", line))
    assert not inside, "unclosed math fence"
    return "\n".join(out)


LINK = re.compile(r"\]\(([^)\s]+)\)")


def rewrite_links(text, repo, commit_of, repo_dir, file_dir, proj, depth, missing):
    """Relative links: to another paper -> its page on this site; anything else -> the
    file on GitHub at the commit that commit_of gives."""
    root = "../" * depth

    def sub(m):
        t = m.group(1)
        if re.match(r"[a-z]+:", t) or t.startswith("#"):
            return m.group(0)
        path, _, frag = t.partition("#")
        full = os.path.normpath(os.path.join(file_dir, path))
        if full.startswith(".."):
            missing.append(t)
            return m.group(0)
        if not os.path.exists(os.path.join(repo_dir, full)):
            if "/" in t or "." in t:      # looks like a path; otherwise it is mathematics such as f](1-x)
                missing.append(t)
            return m.group(0)
        frag = "#" + frag if frag else ""
        mm = re.fullmatch(r"papers/([^/]+)/paper\.md", full)
        if mm:
            return "](%s%s/papers/%s/%s)" % (root, proj, mm.group(1), frag)
        mm = re.fullmatch(r"papers/([^/]+)/README\.md", full)
        if mm:
            return "](%s%s/papers/%s/status/%s)" % (root, proj, mm.group(1), frag)
        return "](https://github.com/%s/blob/%s/%s%s)" % (repo, commit_of(full), full, frag)

    return LINK.sub(sub, text)


def esc(x):
    return html.escape(x, quote=True)


def inline(text):
    """A title as HTML: formulas become the spans that MathJax reads, backticks become code."""
    out = []
    for i, part in enumerate(re.split(r"\$`?([^$`]+)`?\$", text)):
        if i % 2:
            out.append('<span class="math inline">\\(%s\\)</span>' % html.escape(part, quote=False))
        else:
            out.append(re.sub(r"`([^`]+)`", r"<code>\1</code>", html.escape(part, quote=False)))
    return "".join(out)


TEX_CHARS = {"le": "≤", "leq": "≤", "ge": "≥", "geq": "≥", "ne": "≠", "neq": "≠", "times": "×", "cdot": "·",
             "pm": "±", "infty": "∞", "to": "→", "in": "∈"}


def plain(text):
    """A title or description for places that take text only (<title>, meta, link title): formulas lose
    their marks and the common TeX commands become characters.  A command left over is reported by main()."""
    def chars(m):
        t = re.sub(r"\\([A-Za-z]+)", lambda c: TEX_CHARS.get(c.group(1), c.group(0)), m.group(1))
        return t.replace("{", "").replace("}", "") if "\\" not in t else t
    return re.sub(r"\$`?([^$`]+)`?\$", chars, text).replace("`", "")


def plain_texts(paras):
    """Markdown paragraphs with formulas -> plain text, by one call of pandoc."""
    def simple(m):      # pandoc leaves a formula with a fraction or a root in it as TeX
        t, old = m.group(1), None
        while t != old:
            old = t
            t = re.sub(r"\\[dt]?frac\s*(\d)\s*(\d)", r"\1/\2", t)
            t = re.sub(r"\\[dt]?frac\s*(\{[^{}]*\}|\w)\s*(\{[^{}]*\}|\w)",
                       lambda f: "/".join(x if len(x) == 1 else "(%s)" % x[1:-1] if re.search(r"[^\w.]", x[1:-1]) else x[1:-1]
                                          for x in f.groups()), t)
            t = re.sub(r"\\sqrt\s*(?:\{([^{}]*)\}|(\w))", lambda f: r"\text{√}" + (f.group(2) or "(%s)" % f.group(1)), t)
            t = re.sub(r"\\[dt]?binom\s*(?:\{([^{}]*)\}|(\w))\s*(?:\{([^{}]*)\}|(\w))",
                       lambda f: "C(%s,%s)" % (f.group(1) or f.group(2), f.group(3) or f.group(4)), t)
        return "$%s$" % t
    md = "\n\n".join(re.sub(r"\$`?([^$`]+)`?\$", simple, p) for p in paras)
    out = subprocess.run(["pandoc", "-f", "gfm+tex_math_dollars", "-t", "plain", "--wrap=none"], input=md.encode("utf-8"),
                         check=True, stdout=subprocess.PIPE).stdout.decode("utf-8").strip().split("\n\n")
    assert len(out) == len(paras), "a paragraph of claims.md is not one paragraph"
    return [re.sub(r"([_^])\((\w)\)", r"\1\2", unicodedata.normalize("NFC", " ".join(x.split()))) for x in out]


def shorten(text, size):
    """The start of a text, up to the end of a word, and only up to the first formula that is still TeX."""
    text = re.split(r"[\\$]", text)[0]
    if len(text) <= size:
        return text
    return text[:size].rsplit(" ", 1)[0].rstrip(" ,;:(") + " …"


def short(num):
    """AMR-2027-001 -> 2027-001, for the list of reports.  The numbers start again at 001 each year, so the year is needed."""
    return num.split("-", 1)[1]


def lean_status(paper):
    if "lean" in paper:
        return paper["lean"]
    f = paper.get("formal", "")
    if f.startswith("None"):
        return "none"
    if f.startswith("The main theorems are proved"):
        return "main"
    return "partial"


def versions(text):
    v = [int(x) for x in re.findall(r"^(?:20\d\d-\d\d-\d\d) \(version (\d+)", text, re.M)]
    d = re.findall(r"^(20\d\d-\d\d-\d\d)\b", text, re.M)
    return (max(v) if v else None), (max(d) if d else None)


# Topics of the Discrete notes, in the order shown.  A report names its topic in sources.json.
TOPICS = [
    ("words", "Words, sequences and codes", "Subsequences, patterns, universal cycles, suffixient sets and additive codes."),
    ("trees", "Trees and phylogenetics", "Balance indices, universal trees, common subtrees and histories of trees."),
    ("codes", "Identifying codes and domination", "Sets of vertices that locate, separate or dominate."),
    ("graphs", "Graph theory", "Spectra, colorings, width parameters, tokens and temporal graphs."),
    ("processes", "Random processes on graphs", "Colonization, rumour spreading, walks and cover times."),
    ("games", "Games and discrete dynamics", "Subtraction games, pursuit games and rules acting on words and walks."),
    ("geometry", "Packings and geometry", "Packings of bars, finite planes, visibility and convexity."),
    ("extremal", "Extremal and additive combinatorics", "Sumsets, matrices, Ramsey, Schur and Zarankiewicz numbers."),
    ("choice", "Social choice, fair division and matching", "Voting, allocation of goods and chores, and matching."),
    ("models", "Algorithms, algebra and statistical models", "Sorting and packing, matroids, causal and probabilistic models."),
    ("analysis", "Analysis and number theory", "Hardy spaces, sharp inequalities, Dirichlet L-functions and explicit constants."),
]
TOPIC_NAME = {k: v for k, v, _ in TOPICS}
# Rough labels given by the site.  "partial" is used in case of doubt.
KINDS = [
    ("answers", "answers a question", "a question or conjecture stated elsewhere is decided in full; the report says in which reading"),
    ("counterexample", "counterexample", "a conjecture or statement made elsewhere is disproved"),
    ("theorem", "theorem", "a complete result that is not in the form of an answer to a published question"),
    ("partial", "partial", "part of a question; cases remain open"),
    ("computation", "computation", "mainly a finite computation"),
    ("exposition", "exposition", "mainly writes out what follows from known work"),
]
KIND_NAME = {k: v for k, v, _ in KINDS}
LEAN_NAME = {"main": "main theorems", "partial": "partly", "none": "none"}
LEAN_LONG = {"main": "main theorems in Lean", "partial": "partly in Lean", "none": "not in Lean"}

PDFS = []           # (html file, pdf file, report number, commit)
CFG_TITLES = {"a369713": "Factorization posets", "scoring": "Scoring", "kneser": "Kneser graphs", "sumo": "Sumo",
              "soccer": "Soccer", "baseball": "Baseball", "discrete": "Discrete notes"}
PAGES = []          # (path on the site, title, description) of every page written


def pandoc(md, out_file, title, depth, before="", toc=False, enabled=True, desc="", page="page", nav=""):
    os.makedirs(os.path.dirname(out_file), exist_ok=True)
    path = os.path.relpath(os.path.dirname(out_file), OUT).replace(os.sep, "/")
    path = "" if path == "." else path + "/"
    title, desc = plain(title), plain(desc or title)
    PAGES.append((path, title, desc))
    if not enabled:
        open(out_file, "w", encoding="utf-8").write(md)
        return
    if 'class="math ' in md or 'class="math ' in before:      # formulas in generated HTML: make pandoc load MathJax
        md += '\n\n<span hidden="hidden">$0$</span>\n'
    tmp = out_file + ".before"
    open(tmp, "w", encoding="utf-8").write(before)
    cmd = ["pandoc", "-f", "gfm+tex_math_dollars", "-t", "html5", "--mathjax=https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml-full.js", "--standalone",
           "--template", os.path.join(HERE, "template.html"), "-M", "pagetitle=" + title,
           "-V", "root=" + ("../" * depth or "./"), "-V", "canonical=" + CFG["site"] + path,
           "-V", "description=" + esc(desc), "-V", "page=" + page,      # pandoc does not escape -V
           "-V", "og-title=" + esc(title),      # pagetitle can get line breaks and keeps its quotation marks
           "-V", "site=" + CFG["site"], "-V", "og-type=" + ("article" if page == "report" else "website"),
           "--include-before-body", tmp, "-o", out_file]
    if page == "home":
        cmd += ["-V", "home=true"]      # its title is the name of the site
    if nav:
        if nav in CFG_TITLES and nav != "discrete":
            nav = "projects"   # every project page highlights "Projects" in the top navigation
        cmd += ["-V", "nav-" + nav + "=true"]
    if toc:
        cmd += ["--toc", "--toc-depth=2"]
    def run():
        subprocess.run(cmd, input=md.encode("utf-8"), check=True)
        os.remove(tmp)
    PANDOC.append(POOL.submit(run))


POOL = ThreadPoolExecutor(os.cpu_count())
PANDOC = []         # the running calls of pandoc

# Change this number to print every PDF file again, for example after a change of fonts or of MathJax.
PDF_FORMAT = "1"
# The parts of a report page that style.css hides in print, and the parts of its head that do not show.
NOT_PRINTED = [(r"<script>\s*/\* Google Tag Manager.*?</script>\n", 1), (r'<meta (?:name="(?:description|google|twitter)|property=)[^>]*>\n', 13),
               (r'<link rel="(?:canonical|alternate)"[^>]*>\n', 2), (r'<a class="skip".*?</a>\n', 1), (r'<nav aria-label="Sections">.*?</nav>\n', 1),
               (r'<nav class="side".*?</nav>\n', 1), (r'<p class="crumb">.*?</p>\n', 1), (r'<aside class="meta">.*?</aside>\n', 1),
               (r'<section class="summary">.*?</section>\n', None), (r'<nav class="near".*?</nav>\n', None),
               (r'<p><span hidden="hidden">.*?</span></span></p>\n', None), (r"<footer>.*?</footer>\n", 1)]


def print_page(src_html):
    """The page that Chrome prints: a report page without the parts that are not printed.  What is left depends only on
    the report, so its PDF file can be used again when, for example, the next report of the topic gets a title."""
    page = open(src_html, encoding="utf-8").read()
    home = re.search(r'<link rel="canonical" href="([^"]+)">', page).group(1)
    for pattern, count in NOT_PRINTED:
        page, n = re.subn(pattern, "", page, flags=re.S)
        if n != count and (count is not None or n > 1):
            sys.exit("%s: %d parts match %s" % (src_html, n, pattern))
    # a relative link would become a link to a file on the machine that prints the page
    return re.sub(r'(<a\b[^>]*?\shref=")(?![a-z]+:|#)([^"]*)"',
                  lambda m: m.group(1) + esc(urljoin(home, html.unescape(m.group(2)))) + '"', page)


def report_js():
    """The first part of site.js, which runs on the page of a report.  The rest belongs to the list of reports."""
    start, mark, _ = open(os.path.join(HERE, "site.js"), encoding="utf-8").read().partition("  // The list of reports\n")
    if not mark:
        sys.exit("site.js: the line that begins the part for the list is missing")
    return start


def make_pdf(src_html, pdf, number, pcommit, cache):
    """Print one page to a PDF file, or take the file from the cache, and check its text.
    Returns the problems, and whether the mathematics is rendered."""
    page = print_page(src_html)
    math = 'class="math ' in page
    css = open(os.path.join(HERE, "style.css"), encoding="utf-8").read()
    key = hashlib.sha256("\0".join([PDF_FORMAT, page, css, report_js()]).encode("utf-8")).hexdigest()
    kept = os.path.join(cache, key + ".pdf") if cache else ""
    # Temporary, for one run: the files were kept under a key with the whole of the old site.js.
    if kept and not os.path.exists(kept) and os.path.exists("old-site.js"):
        before = hashlib.sha256("\0".join([PDF_FORMAT, page, css, open("old-site.js", encoding="utf-8").read()]).encode("utf-8")).hexdigest()
        if os.path.exists(os.path.join(cache, before + ".pdf")):
            shutil.copyfile(os.path.join(cache, before + ".pdf"), kept)
    if kept:
        USED.add(key + ".pdf")
    if os.path.exists(kept):
        shutil.copyfile(kept, pdf)
        if not check_pdf(pdf, number, pcommit, math, "kept")[0]:
            return [], True
        os.remove(kept)
    src = os.path.join(os.path.dirname(src_html), "print.html")
    open(src, "w", encoding="utf-8").write(page)
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as profile:      # two Chromes cannot share one
        subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--user-data-dir=" + profile,
                        "--virtual-time-budget=180000", "--no-pdf-header-footer",
                        "--print-to-pdf=" + pdf, "file://" + src], check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    os.remove(src)
    problems, rendered = check_pdf(pdf, number, pcommit, math, "new")
    if kept and not problems:
        shutil.copyfile(pdf, kept + ".part")
        os.replace(kept + ".part", kept)
    return problems, rendered


def check_pdf(pdf, number, pcommit, math, origin):
    problems = []
    with open(pdf, "rb") as f:
        whole = f.read().rstrip().endswith(b"%%EOF")
    done = subprocess.run(["pdftotext", pdf, "-"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    if done.returncode or not whole:
        return ["damaged file " + os.path.basename(pdf)], False
    txt = done.stdout.decode("utf-8", "replace")
    pages = txt.count("\f")
    print("pdf (%s):" % origin, os.path.basename(pdf), os.path.getsize(pdf), "bytes,", pages, "pages", flush=True)
    flat = " ".join(unicodedata.normalize("NFKC", txt).split())   # pdftotext keeps the fi ligature
    need = [number, "Not peer reviewed", "No human has verified any proof", "commit " + pcommit[:12]]
    miss = [x for x in need if x not in flat]      # cells of the cover; a wrapped header cell is interleaved by pdftotext
    if miss:
        print("missing:", miss)
        print("first text of the pdf:", repr(flat[:1200]))
        problems.append("cover missing in " + os.path.basename(pdf))
    rendered = not ("\\lbrace" in txt or "\\(" in txt or pages < 3)
    if rendered and math:      # the fonts of MathJax were loaded
        rendered = b"MathJax_" in subprocess.run(["pdffonts", pdf], check=True, stdout=subprocess.PIPE).stdout
    if not rendered:
        problems.append("mathematics not rendered in " + os.path.basename(pdf))
    return problems, rendered


USED = set()        # the files of the PDF cache that belong to this version of the site


def make_pdfs(jobs, cache=None, pauses=(30, 60)):
    """Make all PDF files, several at a time.  Now and then the mathematics is not rendered in one of them; the cause is not known.
    The files without rendered mathematics are made again, all together after each pause (in seconds); the others are kept."""
    found, todo = {}, list(jobs)
    for n, pause in enumerate((0,) + tuple(pauses)):
        if not todo:
            break
        if n:
            print("pdf: attempt %d after %d seconds for %d files without rendered mathematics: %s" % (
                n + 1, pause, len(todo), ", ".join(os.path.basename(x[1]) for x in todo)), flush=True)
            time.sleep(pause)
        again = []
        for job, (bad, rendered) in zip(todo, POOL.map(lambda job: make_pdf(*job, cache), todo)):
            found[job[1]] = bad
            if not rendered:
                again.append(job)
        todo = again
    if cache:
        for f in os.listdir(cache):
            if f not in USED:
                os.remove(os.path.join(cache, f))
    return [x for job in jobs for x in found[job[1]]]


def main():
    args = sys.argv[1:]
    global OUT
    out = OUT = os.path.abspath(args[0])
    src = os.path.abspath(args[args.index("--src") + 1]) if "--src" in args else None
    use_pandoc = "--no-pandoc" not in args
    pdf_cache = os.path.abspath(args[args.index("--pdf-cache") + 1]) if "--pdf-cache" in args else None
    if pdf_cache:
        os.makedirs(pdf_cache, exist_ok=True)
    if os.path.exists(out):
        sys.exit("output directory exists: " + out)
    os.makedirs(out)
    work = out + ".src"
    problems, index_rows = [], {}
    meta, texts = {}, {}

    for proj, p in CFG["projects"].items():
        repo, commit = p["repo"], p["commit"]
        if src:
            p["_dir"] = os.path.join(src, proj)
        else:
            p["_dir"] = os.path.join(work, proj)
            fetch(repo, commit, p["_dir"])
        p["_changes"] = last_changes(p["_dir"], commit)
        for paper in p["papers"]:
            num = paper["number"]
            text = open(os.path.join(p["_dir"], "papers", paper["dir"], "paper.md"), encoding="utf-8").read()
            text = "\n".join(l for l in text.split("\n") if not l.startswith("Rendering note:"))
            text = old_form(text)
            texts[num] = text
            dates = re.findall(r"^(20\d\d-\d\d-\d\d)\b", text, re.M)
            ver, date = versions(text)
            meta[num] = {"num": num, "proj": proj, "dir": paper["dir"],
                         "title": re.search(r"^# (.+)$", text, re.M).group(1).strip(),
                         "version": ver, "date": date, "first": min(dates) if dates else None,
                         "topic": paper.get("topic"), "kind": paper.get("kind"),
                         "lean": lean_status(paper), "follows": paper.get("follows", [])}
            if proj == "discrete" and (meta[num]["topic"] not in TOPIC_NAME or meta[num]["kind"] not in KIND_NAME):
                problems.append("%s: missing or unknown topic/kind in sources.json" % num)
    if problems:
        sys.exit("\n".join(problems))
    followed = {}
    for m in meta.values():
        for n in m["follows"]:
            if n not in meta:
                problems.append("%s follows an unknown report %s" % (m["num"], n))
            followed.setdefault(n, []).append(m["num"])
    groups = {}
    for m in meta.values():
        groups.setdefault(m["topic"] or m["proj"], []).append(m)
    for g in groups.values():
        g.sort(key=lambda m: m["num"])
    claims = dict((m.group(2), m.group(1)) for m in re.finditer(
        r"^- (\*\*(AMR-\d{4}-\d+)\.\*\* .*)$",
        open(os.path.join(HERE, "content", "discrete", "claims.md"), encoding="utf-8").read(), re.M))
    for m in meta.values():
        if m["proj"] == "discrete" and m["num"] not in claims:
            problems.append("%s: no paragraph in content/discrete/claims.md" % m["num"])
    for n in claims:
        if n not in meta:
            problems.append("claims.md has a paragraph for an unknown report " + n)
    claim_text = dict(zip(claims, plain_texts([c.split("** ", 1)[1] for c in claims.values()]))) if use_pandoc else {}

    def href(n, root):
        m = meta[n]
        if root == "../" and m["proj"] == "discrete":      # from discrete/index.html
            return "papers/%s/" % m["dir"]
        return "%s%s/papers/%s/" % (root, m["proj"], m["dir"])

    def numlinks(nums, root):
        return ", ".join('<a href="%s" title="%s">%s</a>' % (href(n, root), esc(plain(meta[n]["title"])), n) for n in nums)

    def tags(m, long=False):
        out = []
        if m["kind"]:
            out.append('<span class="tag kind-%s">%s</span>' % (m["kind"], KIND_NAME[m["kind"]]))
        if m["lean"] != "none" or long:
            out.append('<span class="tag lean-%s">%s</span>' % (m["lean"], LEAN_LONG[m["lean"]]))
        return "".join(out)

    def table(rows, root):
        out = ['<table class="reports">', "<thead><tr><th style=\"width:4.8rem\"><abbr title=\"Report number AMR-year-nnn\">AMR</abbr></th><th>Title</th><th>Result</th><th>Lean</th><th>Dated</th></tr></thead>", "<tbody>"]
        for m in rows:
            fol = '<span class="follows">follows %s</span>' % numlinks(m["follows"], root) if m["follows"] else ""
            out.append('<tr data-topic="%s" data-kind="%s" data-lean="%s"><td class="num">%s</td>'
                       '<td class="title"><a href="%s">%s</a>%s</td><td class="res"><span class="tag kind-%s">%s</span></td>'
                       '<td class="lean lean-%s"><span class="lbl">Lean: </span>%s</td><td class="date">%s%s</td></tr>'
                       % (m["topic"], m["kind"], m["lean"], short(m["num"]), href(m["num"], root), inline(m["title"]), fol,
                          m["kind"], KIND_NAME[m["kind"]], m["lean"], LEAN_NAME[m["lean"]], m["date"] or "",
                          ' <span class="ver">v%d</span>' % m["version"] if m["version"] and m["version"] > 1 else ""))
        out += ["</tbody>", "</table>"]
        return "\n".join(out)

    def discrete_list():
        def buttons(name, label, items):
            b = ['<button type="button" data-f="%s" data-v="" aria-pressed="true">all</button>' % name]
            b += ['<button type="button" data-f="%s" data-v="%s" aria-pressed="false">%s</button>' % (name, k, v) for k, v in items]
            return '<div class="fgroup" role="group" aria-label="%s"><span class="flabel">%s</span>%s</div>' % (label, label, "".join(b))
        used = set(m["kind"] for m in meta.values() if m["proj"] == "discrete")
        out = ['<details class="filters" hidden><summary>Search and filter</summary>',
               '<p class="search"><label for="q">Search number, title or summary</label> <input id="q" type="search" autocomplete="off"></p>',
               buttons("topic", "Topic", [(k, v) for k, v, _ in TOPICS]),
               buttons("kind", "Result", [(k, v) for k, v, _ in KINDS if k in used]),
               buttons("lean", "Lean", [("main", "main theorems"), ("partial", "partly"), ("none", "none")]),
               '<p class="count" role="status" aria-live="polite"></p>', "</details>",
               '<details class="legend"><summary>What the result labels mean</summary><dl>']
        out += ["<dt>%s</dt><dd>%s</dd>" % (v, d) for k, v, d in KINDS if k in used]
        out += ["</dl><p>The labels are a rough guide written by AI systems and were not reviewed. What a report claims is what its text says.</p></details>"]
        out.append('<ul class="topicnav">' + "".join(
            '<li><a href="#%s">%s</a> <span class="n">%d</span></li>' % (k, v, len(groups.get(k, []))) for k, v, _ in TOPICS) + "</ul>")
        for k, v, _ in TOPICS:
            out += ['<section class="group" data-topic="%s">' % k, '<h2 id="%s">%s</h2>' % (k, v),
                    '<p class="more"><a href="topics/%s/">What these %d reports claim</a></p>' % (k, len(groups.get(k, []))),
                    table(groups.get(k, []), "../"), "</section>"]
        return "\n".join(out)

    feed = json.load(open(os.path.join(HERE, "feed.json"), encoding="utf-8"))

    def recent():
        out, seen = ['<ol class="recent">'], set()
        by_path = {"%s/papers/%s/" % (m["proj"], m["dir"]): m for m in meta.values()}
        for e in feed:
            m = by_path.get(e["path"])
            if m is None or e["path"] in seen:
                continue
            seen.add(e["path"])
            where = TOPIC_NAME[m["topic"]] if m["topic"] else CFG_TITLES[m["proj"]]
            out.append('<li><span class="when">%s</span><a href="%s">%s</a><span class="sub">%s%s · %s</span></li>'
                       % (e["updated"][:10], e["path"], inline(m["title"]), m["num"],
                          ", version %d" % m["version"] if m["version"] and m["version"] > 1 else "", where))
            if len(seen) == 10:
                break
        out.append("</ol>")
        return "\n".join(out)

    def stats():
        d = sum(1 for m in meta.values() if m["proj"] == "discrete")
        lean = sum(1 for m in meta.values() if m["lean"] != "none")
        return ('<dl class="stats"><div><dt>reports</dt><dd>%d</dd></div><div><dt>with some or all of it in Lean 4</dt><dd>%d</dd></div>'
                '<div><dt>in Discrete notes</dt><dd>%d</dd></div></dl>') % (len(meta), lean, d)

    def topic_index(root):
        return '<ul class="topics">' + "".join(
            '<li><a href="%sdiscrete/topics/%s/">%s</a><span class="n">%d</span><span class="sub">%s</span></li>'
            % (root, k, v, len(groups.get(k, [])), d) for k, v, d in TOPICS) + "</ul>"

    for proj, p in CFG["projects"].items():
        repo = p["repo"]
        repo_dir = p["_dir"]
        rows = []
        for paper in p["papers"]:
            d = "papers/" + paper["dir"]
            m = meta[paper["number"]]
            commit = p["_changes"][d]
            commit_of = lambda path: commit if path.startswith(d + "/") else p["_changes"].get(path, p["commit"])
            text, title, ver, date = texts[m["num"]], m["title"], m["version"], m["date"]
            missing = []
            depth = 3
            body = rewrite_links(math_fences(text), repo, commit_of, repo_dir, d, proj, depth, missing)
            if m["num"] in claims:      # below the title
                para = claims[m["num"]].split("** ", 1)[1].replace("](papers/", "](../../papers/")
                para = re.sub(r" (?=Evidence: )", "\n\n", para, count=1)
                body = re.sub(r"^(# .+)$", lambda h: "\n".join([
                    h.group(1), "", '<section class="summary">', '<p class="label">Summary</p>', "", para, "",
                    '<p class="note">A summary written by AI systems, not a statement of theorems. The exact statements, hypotheses and evidence are in the report below.</p>',
                    "</section>", ""]), body, count=1, flags=re.M)
            has_status = os.path.exists(os.path.join(repo_dir, d, "README.md"))
            gh = "https://github.com/%s/blob/%s/%s" % (repo, commit, d)
            tag = "v%d" % ver if ver else (date or "undated")
            pdf_name = "%s-%s.pdf" % (paper["number"], tag)
            if m["topic"]:
                crumb = '<a href="../../">Discrete notes</a> / <a href="../../topics/%s/">%s</a>' % (m["topic"], TOPIC_NAME[m["topic"]])
                group = groups[m["topic"]]
            else:
                crumb = '<a href="../../">%s</a>' % CFG_TITLES[proj]
                group = groups[proj]
            box = ['<p class="crumb">%s</p>' % crumb, '<aside class="meta">',
                   '<p class="head"><span class="num">%s</span>%s</p>' % (paper["number"], tags(m, long=True)),
                   '<p class="status">AI research report; not peer reviewed; no human has verified it.</p>',
                   "<dl>",
                   "<dt>Version</dt><dd>%s%s</dd>" % ("version %d" % ver if ver else "see the dates below the title",
                                                     ", last dated %s" % date if date else ""),
                   '<dt>PDF</dt><dd><a href="%s">%s</a> (this version, generated from the same commit)</dd>' % (pdf_name, pdf_name)]
            if m["follows"]:
                box.append("<dt>Follows</dt><dd>%s</dd>" % numlinks(m["follows"], "../../../"))
            if m["num"] in followed:
                box.append("<dt>Followed by</dt><dd>%s</dd>" % numlinks(sorted(followed[m["num"]]), "../../../"))
            box.append('<dt>Source</dt><dd><a href="%s/paper.md">paper.md</a> at commit <code>%s</code> of <code>%s</code></dd>'
                       % (gh, commit[:7], repo))
            if has_status:
                box.append('<dt>Evidence</dt><dd><a href="status/">status, reproduction and (where present) the ledger of statements</a></dd>')
            box.append("</dl></aside>")
            i = group.index(m)
            near = ['<nav class="near" aria-label="Neighbouring reports">']
            for cls, label, j in (("prev", "Previous", i - 1), ("next", "Next", i + 1)):
                if 0 <= j < len(group):
                    near.append('<a class="%s" href="%s"><span>%s%s</span>%s · %s</a>' % (
                        cls, href(group[j]["num"], "../../../"), label, " in this topic" if m["topic"] else " report",
                        group[j]["num"], inline(group[j]["title"])))
            near.append("</nav>")
            if len(near) > 2:
                body = body + "\n\n" + "\n".join(near) + "\n"
            cover = ['<section class="cover">', '<p class="cv-series">AI Mathematics Research Reports</p>',
                     '<p class="cv-num">%s</p>' % paper["number"], '<p class="cv-title">%s</p>' % inline(title),
                     "<table>",
                     "<tr><th>Version</th><td>%s%s</td></tr>" % ("%d" % ver if ver else "not numbered", ", dated %s" % date if date else ""),
                     "<tr><th>Source</th><td>commit %s of github.com/%s, file %s/paper.md</td></tr>" % (commit, repo, d),
                     "<tr><th>Produced by</th><td>AI systems (%s); see the provenance section of the report</td></tr>"
                     % paper.get("producers", "Anthropic Claude, OpenAI Codex"),
                     "<tr><th>Peer review</th><td>None. Not peer reviewed.</td></tr>",
                     "<tr><th>Human verification</th><td>None. No human has verified any proof, computation or formalization.</td></tr>",
                     "<tr><th>Formalization</th><td>%s</td></tr>" % html.escape(paper.get("formal", "See the status paragraph at the start of the report.")),
                     "<tr><th>Novelty</th><td>Not established beyond the searches described in the report.</td></tr>",
                     "<tr><th>Online</th><td>%s%s/%s/</td></tr>" % (CFG["site"], proj, d),
                     "</table>", "</section>"]
            box = cover + box
            PDFS.append((os.path.join(out, proj, d, "index.html"), os.path.join(out, proj, d, pdf_name), paper["number"], commit))
            desc = ("%s%s. %s%s AI research report; not peer reviewed; no human verification."
                    % (paper["number"], ", version %d" % ver if ver else "", title,
                       "" if plain(title).endswith(("?", "!")) else "."))
            start = shorten(claim_text.get(m["num"], ""), 200)
            if len(start) >= 60:
                desc = "AI report, not peer reviewed. " + start
            pandoc(body, os.path.join(out, proj, d, "index.html"), title, depth,
                   before="\n".join(box), toc=True, enabled=use_pandoc, page="report",
                   nav="discrete" if proj == "discrete" else proj,
                   desc=desc)
            if has_status:
                st = open(os.path.join(repo_dir, d, "README.md"), encoding="utf-8").read()
                st = rewrite_links(math_fences(st), repo, commit_of, repo_dir, d, proj, 4, missing)
                st = st.replace("](../../%s/papers/%s/)" % (proj, paper["dir"]), "](../)")
                pandoc(st, os.path.join(out, proj, d, "status", "index.html"),
                       paper["number"] + " status", 4,
                       before='<p class="crumb"><a href="../">&larr; %s: the paper</a></p>' % paper["number"],
                       enabled=use_pandoc, page="status", nav=proj,
                       desc="%s: status, evidence for each statement, and how to reproduce." % paper["number"])
            for t in missing:
                problems.append("%s/%s: link target not found: %s" % (proj, d, t))
            # ledger check: every Lean name listed for this paper must be declared in its Lean files
            if "lean_names" in paper:
                ld = os.path.join(repo_dir, paper["lean_dir"])
                lean = "\n".join(open(os.path.join(ld, f), encoding="utf-8").read()
                                 for f in sorted(os.listdir(ld)) if f.endswith(".lean"))
                for name in paper["lean_names"]:
                    if not re.search(r"^(?:theorem|lemma) %s\b" % re.escape(name), lean, re.M):
                        problems.append("%s: Lean declaration not found: %s" % (paper["number"], name))
                for bad in ("sorry", "native_decide", "admit"):
                    if re.search(r"\b%s\b" % bad, lean):
                        problems.append("%s: '%s' occurs in %s" % (paper["number"], bad, paper["lean_dir"]))
                if re.search(r"^axiom\b", lean, re.M):
                    problems.append("%s: an axiom is declared in %s" % (paper["number"], paper["lean_dir"]))
            rows.append("| %s | [%s](papers/%s/) | %s | %s |" % (
                paper["number"], title, paper["dir"],
                "version %d" % ver if ver else "", "[status](papers/%s/status/)" % paper["dir"] if has_status else ""))
        index_rows[proj] = "\n".join(["| Report | Title | Version | Evidence |", "|---|---|---|---|"] + rows)

    # hand-written pages
    croot = os.path.join(HERE, "content")
    for dp, _, files in os.walk(croot):
        for f in files:
            if not f.endswith(".md") or f == "claims.md":
                continue
            rel = os.path.relpath(os.path.join(dp, f), croot)
            parts = rel.split(os.sep)[:-1]
            md = open(os.path.join(dp, f), encoding="utf-8").read()
            for proj, p in CFG["projects"].items():
                md = md.replace("{{papers:%s}}" % proj, index_rows.get(proj, ""))
                md = md.replace("{{commit:%s}}" % proj, p["commit"][:7])
                md = md.replace("{{repo:%s}}" % proj, "https://github.com/" + p["repo"])
            root = "../" * len(parts) or "./"
            for key, make in (("stats", stats), ("recent", recent), ("discrete-list", discrete_list),
                              ("topics", lambda: topic_index("" if not parts else root))):
                if "{{%s}}" % key in md:
                    md = md.replace("{{%s}}" % key, make())
            md = md.replace("{{count:discrete}}", str(sum(1 for m in meta.values() if m["proj"] == "discrete")))
            if "{{" in md:
                problems.append("unfilled placeholder in " + rel)
            title = re.search(r"^# (.+)$", md, re.M).group(1).strip()
            dm = re.search(r"<!-- description: (.+?) -->", md)
            if not dm:
                problems.append("no description in " + rel)
            pandoc(md, os.path.join(out, *parts, "index.html"), title, len(parts), enabled=use_pandoc,
                   desc=dm.group(1) if dm else "", page="home" if not parts else "hub",
                   nav=parts[0] if parts else "")

    for k, v, d in TOPICS:
        rows = groups.get(k, [])
        md = ['<p class="crumb"><a href="../../">Discrete notes</a> / topic</p>', "", "# " + v, "",
              "%s %d reports. Each paragraph says what a report claims and what supports it; these summaries are not statements of theorems, and the exact statements, hypotheses and evidence are in the reports. "
              "AI-produced; not peer reviewed; no human has verified any proof, computation or formalization. Novelty is not claimed." % (d, len(rows)), "",
              '<ul class="topicnav">' + "".join(
                  '<li><a href="../%s/"%s>%s</a></li>' % (a, ' aria-current="page"' if a == k else "", b) for a, b, _ in TOPICS) + "</ul>", ""]
        for m in rows:
            para = claims.get(m["num"], "").replace("](papers/", "](../../papers/")
            fol = ' <span class="follows">follows %s</span>' % numlinks(m["follows"], "../../../") if m["follows"] else ""
            md += ['<section class="claim" id="%s">' % m["num"].lower(),
                   '<h2><a href="%s">%s</a></h2>' % (href(m["num"], "../../../"), inline(m["title"])),
                   '<p class="line">%s<span class="when">%s</span>%s</p>' % (tags(m, long=True), m["date"] or "", fol), "", para, "", "</section>", ""]
        pandoc("\n".join(md), os.path.join(out, "discrete", "topics", k, "index.html"), v, 3, enabled=use_pandoc,
               page="topic", nav="discrete",
               desc="Discrete notes, %s: %d AI-produced reports and what each claims. Not peer reviewed." % (v.lower(), len(rows)))

    for job in PANDOC:
        job.result()
    # the summaries as plain text; site.js loads them when the search box is used
    json.dump({short(m["num"]): claim_text[m["num"]] for m in meta.values() if m["num"] in claim_text},
              open(os.path.join(out, "discrete", "summaries.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    for f in ("style.css", "site.js", "og.png"):
        shutil.copy(os.path.join(HERE, f), os.path.join(out, f))
    open(os.path.join(out, ".nojekyll"), "w").close()
    if "--pdf" in args:
        problems += make_pdfs(PDFS, pdf_cache)
    site = CFG["site"]
    if use_pandoc:      # a formula block that was left as TeX source
        for path, _, _ in PAGES:
            if re.search(r'<pre\s+class="math', open(os.path.join(out, path, "index.html"), encoding="utf-8").read()):
                problems.append("formula left as source text in " + (path or "index.html"))
    for path, title, desc in PAGES:
        if re.search(r"[\\$]", title + desc):
            problems.append("TeX left in the title or description of " + (path or "index.html"))
    # sitemap and robots
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    sm += ["<url><loc>%s</loc></url>" % esc(site + p) for p, _, _ in sorted(PAGES)]
    open(os.path.join(out, "sitemap.xml"), "w", encoding="utf-8").write("\n".join(sm + ["</urlset>", ""]))
    open(os.path.join(out, "robots.txt"), "w").write("User-agent: *\nAllow: /\n\nSitemap: %ssitemap.xml\n" % site)
    # Atom feed: new versions and changes of status only (feed.json, newest first)
    known = set(p for p, _, _ in PAGES)
    at = ['<?xml version="1.0" encoding="UTF-8"?>', '<feed xmlns="http://www.w3.org/2005/Atom">',
          "<title>AI Mathematics Research Reports: versions and changes of status</title>",
          '<link href="%s"/>' % site, '<link rel="self" href="%sfeed.xml"/>' % site,
          "<id>%s</id>" % site, "<updated>%s</updated>" % feed[0]["updated"],
          "<author><name>jacksundaynature (AI-produced reports; not peer reviewed)</name></author>"]
    for e in feed:
        if e["path"] not in known:
            problems.append("feed entry points to a page that does not exist: " + e["path"])
        at += ["<entry>", "<title>%s</title>" % esc(e["title"]), '<link href="%s"/>' % esc(site + e["path"]),
               "<id>%s#%s</id>" % (esc(site + e["path"]), esc(e["id"])), "<updated>%s</updated>" % e["updated"],
               "<summary>%s</summary>" % esc(e["summary"]), "</entry>"]
    open(os.path.join(out, "feed.xml"), "w", encoding="utf-8").write("\n".join(at + ["</feed>", ""]))
    if os.path.isdir(work):
        shutil.rmtree(work)
    n = sum(len(fs) for _, _, fs in os.walk(out))
    print("files written:", n)
    for x in problems:
        print("PROBLEM:", x)
    sys.exit(1 if problems else 0)


main()
