#!/usr/bin/env python3
"""Build the site: fetch each source repository at the commit pinned in sources.json,
turn the Markdown papers into HTML pages with pandoc, and render the hand-written pages
in content/.  Standard library only.  Usage: python3 build.py OUT [--src DIR] [--no-pandoc]

--src DIR     use DIR/<project> as an existing checkout instead of fetching
--no-pandoc   run every step except pandoc (checks links and the ledger names)
"""
import html, json, os, re, shutil, subprocess, sys, time, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
CFG = json.load(open(os.path.join(HERE, "sources.json"), encoding="utf-8"))


def fetch(repo, commit, dest):
    os.makedirs(dest)
    run = lambda *a: subprocess.run(["git", "-C", dest] + list(a), check=True)
    run("init", "-q")
    run("fetch", "-q", "--depth", "1", "https://github.com/%s.git" % repo, commit)
    run("checkout", "-q", "FETCH_HEAD")


def old_form(text):
    """The formulas as they were before discrete-notes/tools/formulas.py: \\operatorname{name}, < and not <{} before a letter, and no zero width space after a formula, and \\tag{1} for the number of a formula."""
    text = re.sub(r"\\mathop\{\\mathrm\{([A-Za-z]+)\}\}\\nolimits(?:\{\}(?=[A-Za-z]))?", r"\\operatorname{\1}", text)
    text = re.sub(r"<\{\}(?=[A-Za-z])", "<", text)
    text = re.sub(r"\\qquad\\text\{\(([^{}]*)\)\}(?=\n[ >]*```)", r"\\tag{\1}", text)
    return re.sub(r"\$`([^`$]+)`\$(?:&#8203;)?", r"$\1$", text)


def math_fences(text):
    """```math fences -> $$ displays, and $`...`$ -> $...$ (pandoc reads these with tex_math_dollars)."""
    out, inside = [], False
    for line in text.split("\n"):
        s = line.strip()
        if not inside and s == "```math":
            inside = True
            out += ["", "$$"]
        elif inside and s == "```":
            inside = False
            out += ["$$", ""]
        else:
            out.append(line if inside else re.sub(r"\$`([^`$]+)`\$", r"$\1$", line))
    assert not inside, "unclosed math fence"
    return "\n".join(out)


LINK = re.compile(r"\]\(([^)\s]+)\)")


def rewrite_links(text, repo, commit, repo_dir, file_dir, proj, depth, missing):
    """Relative links: to another paper -> its page on this site; anything else -> the
    file on GitHub at the pinned commit."""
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
        return "](https://github.com/%s/blob/%s/%s%s)" % (repo, commit, full, frag)

    return LINK.sub(sub, text)


def versions(text):
    v = [int(x) for x in re.findall(r"^(?:20\d\d-\d\d-\d\d) \(version (\d+)", text, re.M)]
    d = re.findall(r"^(20\d\d-\d\d-\d\d)\b", text, re.M)
    return (max(v) if v else None), (max(d) if d else None)


PDFS = []           # (html file, pdf file, report number)
PAGES = []          # (path on the site, title, description) of every page written


def pandoc(md, out_file, title, depth, before="", toc=False, enabled=True, desc=""):
    os.makedirs(os.path.dirname(out_file), exist_ok=True)
    path = os.path.relpath(os.path.dirname(out_file), OUT).replace(os.sep, "/")
    path = "" if path == "." else path + "/"
    desc = desc or title
    PAGES.append((path, title, desc))
    if not enabled:
        open(out_file, "w", encoding="utf-8").write(md)
        return
    tmp = out_file + ".before"
    open(tmp, "w", encoding="utf-8").write(before)
    cmd = ["pandoc", "-f", "gfm+tex_math_dollars", "-t", "html5", "--mathjax=https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml-full.js", "--standalone",
           "--template", os.path.join(HERE, "template.html"), "-M", "pagetitle=" + title,
           "-V", "root=" + ("../" * depth or "./"), "-V", "canonical=" + CFG["site"] + path,
           "-V", "description=" + desc, "--include-before-body", tmp, "-o", out_file]
    if toc:
        cmd += ["--toc", "--toc-depth=2"]
    subprocess.run(cmd, input=md.encode("utf-8"), check=True)
    os.remove(tmp)


def make_pdf(src_html, pdf, number, pcommit):
    """Print one page to a PDF file and check its text.  Returns the problems, and whether the mathematics is rendered."""
    problems = []
    subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu",
                    "--virtual-time-budget=180000", "--no-pdf-header-footer",
                    "--print-to-pdf=" + pdf, "file://" + src_html], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    txt = subprocess.run(["pdftotext", pdf, "-"], check=True, stdout=subprocess.PIPE).stdout.decode("utf-8", "replace")
    pages = txt.count("\f")
    print("pdf:", os.path.basename(pdf), os.path.getsize(pdf), "bytes,", pages, "pages", flush=True)
    flat = " ".join(unicodedata.normalize("NFKC", txt).split())   # pdftotext keeps the fi ligature
    need = [number, "Not peer reviewed", "No human has verified any proof", "commit " + pcommit[:12]]
    miss = [x for x in need if x not in flat]      # cells of the cover; a wrapped header cell is interleaved by pdftotext
    if miss:
        print("missing:", miss)
        print("first text of the pdf:", repr(flat[:1200]))
        problems.append("cover missing in " + os.path.basename(pdf))
    rendered = not ("\\lbrace" in txt or "\\(" in txt or pages < 3)
    if not rendered:
        problems.append("mathematics not rendered in " + os.path.basename(pdf))
    return problems, rendered


def make_pdfs(jobs, pauses=(30, 60)):
    """Make all PDF files.  Now and then the mathematics is not rendered in one of them; the cause is not known.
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
        for job in todo:
            found[job[1]], rendered = make_pdf(*job)
            if not rendered:
                again.append(job)
        todo = again
    return [x for job in jobs for x in found[job[1]]]


def main():
    args = sys.argv[1:]
    global OUT
    out = OUT = os.path.abspath(args[0])
    src = os.path.abspath(args[args.index("--src") + 1]) if "--src" in args else None
    use_pandoc = "--no-pandoc" not in args
    if os.path.exists(out):
        sys.exit("output directory exists: " + out)
    os.makedirs(out)
    work = out + ".src"
    problems, index_rows = [], {}

    for proj, p in CFG["projects"].items():
        repo, commit = p["repo"], p["commit"]
        if src:
            repo_dir = os.path.join(src, proj)
        else:
            repo_dir = os.path.join(work, proj)
            fetch(repo, commit, repo_dir)
        rows = []
        for paper in p["papers"]:
            d = "papers/" + paper["dir"]
            text = open(os.path.join(repo_dir, d, "paper.md"), encoding="utf-8").read()
            text = "\n".join(l for l in text.split("\n") if not l.startswith("Rendering note:"))
            text = old_form(text)
            title = re.search(r"^# (.+)$", text, re.M).group(1).strip()
            ver, date = versions(text)
            missing = []
            depth = 3
            body = rewrite_links(math_fences(text), repo, commit, repo_dir, d, proj, depth, missing)
            has_status = os.path.exists(os.path.join(repo_dir, d, "README.md"))
            gh = "https://github.com/%s/blob/%s/%s" % (repo, commit, d)
            box = ['<aside class="meta"><dl>',
                   "<dt>Report</dt><dd>%s</dd>" % paper["number"],
                   "<dt>Status</dt><dd>AI research report; not peer reviewed; no human has verified it</dd>",
                   "<dt>Version</dt><dd>%s%s</dd>" % ("version %d" % ver if ver else "see the dates below the title",
                                                     ", last dated %s" % date if date else ""),
                   '<dt>Source</dt><dd><a href="%s/paper.md">paper.md</a> at commit <code>%s</code> of <code>%s</code></dd>'
                   % (gh, commit[:7], repo)]
            if has_status:
                box.append('<dt>Evidence</dt><dd><a href="status/">status, reproduction and (where present) the ledger of statements</a></dd>')
            tag = "v%d" % ver if ver else (date or "undated")
            pdf_name = "%s-%s.pdf" % (paper["number"], tag)
            box.append('<dt>PDF</dt><dd><a href="%s">%s</a> (this version, generated from the same commit)</dd>' % (pdf_name, pdf_name))
            box.append("</dl></aside>")
            cover = ['<section class="cover">', '<p class="cv-series">AI Mathematics Research Reports</p>',
                     '<p class="cv-num">%s</p>' % paper["number"], '<p class="cv-title">%s</p>' % html.escape(title),
                     "<table>",
                     "<tr><th>Version</th><td>%s%s</td></tr>" % ("%d" % ver if ver else "not numbered", ", dated %s" % date if date else ""),
                     "<tr><th>Source</th><td>commit %s of github.com/%s, file %s/paper.md</td></tr>" % (commit, repo, d),
                     "<tr><th>Produced by</th><td>AI systems (Anthropic Claude, OpenAI Codex); see the provenance section of the report</td></tr>",
                     "<tr><th>Peer review</th><td>None. Not peer reviewed.</td></tr>",
                     "<tr><th>Human verification</th><td>None. No human has verified any proof, computation or formalization.</td></tr>",
                     "<tr><th>Formalization</th><td>%s</td></tr>" % html.escape(paper.get("formal", "See the status paragraph at the start of the report.")),
                     "<tr><th>Novelty</th><td>Not established beyond the searches described in the report.</td></tr>",
                     "<tr><th>Online</th><td>%s%s/%s/</td></tr>" % (CFG["site"], proj, d),
                     "</table>", "</section>"]
            box = cover + box
            PDFS.append((os.path.join(out, proj, d, "index.html"), os.path.join(out, proj, d, pdf_name), paper["number"], commit))
            pandoc(body, os.path.join(out, proj, d, "index.html"), title, depth,
                   before="\n".join(box), toc=True, enabled=use_pandoc,
                   desc="%s%s. %s. AI research report; not peer reviewed; no human verification."
                        % (paper["number"], ", version %d" % ver if ver else "", title))
            if has_status:
                st = open(os.path.join(repo_dir, d, "README.md"), encoding="utf-8").read()
                st = rewrite_links(math_fences(st), repo, commit, repo_dir, d, proj, 4, missing)
                st = st.replace("](../../%s/papers/%s/)" % (proj, paper["dir"]), "](../)")
                pandoc(st, os.path.join(out, proj, d, "status", "index.html"),
                       paper["number"] + " status", 4,
                       before='<p class="crumb"><a href="../">&larr; %s: the paper</a></p>' % paper["number"],
                       enabled=use_pandoc,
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
            if not f.endswith(".md"):
                continue
            rel = os.path.relpath(os.path.join(dp, f), croot)
            parts = rel.split(os.sep)[:-1]
            md = open(os.path.join(dp, f), encoding="utf-8").read()
            for proj, p in CFG["projects"].items():
                md = md.replace("{{papers:%s}}" % proj, index_rows.get(proj, ""))
                md = md.replace("{{commit:%s}}" % proj, p["commit"][:7])
                md = md.replace("{{repo:%s}}" % proj, "https://github.com/" + p["repo"])
            if "{{" in md:
                problems.append("unfilled placeholder in " + rel)
            title = re.search(r"^# (.+)$", md, re.M).group(1).strip()
            dm = re.search(r"<!-- description: (.+?) -->", md)
            if not dm:
                problems.append("no description in " + rel)
            pandoc(md, os.path.join(out, *parts, "index.html"), title, len(parts), enabled=use_pandoc,
                   desc=dm.group(1) if dm else "")

    shutil.copy(os.path.join(HERE, "style.css"), os.path.join(out, "style.css"))
    open(os.path.join(out, ".nojekyll"), "w").close()
    if "--pdf" in args:
        problems += make_pdfs(PDFS)
    site = CFG["site"]
    esc = lambda x: html.escape(x, quote=True)
    # sitemap and robots
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    sm += ["<url><loc>%s</loc></url>" % esc(site + p) for p, _, _ in sorted(PAGES)]
    open(os.path.join(out, "sitemap.xml"), "w", encoding="utf-8").write("\n".join(sm + ["</urlset>", ""]))
    open(os.path.join(out, "robots.txt"), "w").write("User-agent: *\nAllow: /\n\nSitemap: %ssitemap.xml\n" % site)
    # Atom feed: new versions and changes of status only (feed.json, newest first)
    feed = json.load(open(os.path.join(HERE, "feed.json"), encoding="utf-8"))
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
