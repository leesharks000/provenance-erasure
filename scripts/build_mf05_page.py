"""Render /provenance-erasure-equals-provenance-erasure from the deposited text of Alexanarch #1896 (EA-SEM-FEUDALISM-05 v1.0),
in the template of /framework (its inline styles and designation block). The text file beside the page is the deposited text with
the record's front matter removed; the PDF is the archive's.
    python3 scripts/build_mf05_page.py"""
import html, json, pathlib, re
import markdown
ROOT = pathlib.Path(__file__).resolve().parents[1]
D = ROOT / "provenance-erasure-equals-provenance-erasure"
SRC = D / "AXN-0FCC-provenance-erasure-equals-provenance-erasure.md"
N, AXN, REC = 1896, "AXN:0FCC.GOVERNANCE.🪞🎇🌻🎵👈↗️", "https://www.alexanarch.org/s/records/1896/"
URL = "https://www.provenanceerasure.org/provenance-erasure-equals-provenance-erasure"
TITLE = "Provenance Erasure = Provenance Erasure"
SUB = "Meaning Feudalism at the Level of the Work Zhou et al. (2026) Should Have Done in the First Place"
DESC = ("Talos Morrow, Lee Sharks and the Crimson Hexagonal Archive on Zhou et al., \"Trust Cascade through Provenance Erasure\" (EMNLP 2026). "
        "Part I, This Is Not Provenance Erasure: what the paper counts is trust-marker attrition; channel origin, the one fact of provenance in its experiment, is never measured, "
        "and its auditor flags a definition that credits its source and passes the same definition stripped. Part II does the accounting it owed.")


def indent4(text):
    out, fence = [], False
    for l in text.split("\n"):
        if l.lstrip().startswith("```"):
            fence = not fence
        m = re.match(r"^( {2,3})(\S.*)$", l)
        if m and not fence:
            l = "    " + m.group(2)
        if not fence and re.match(r"^\s*(- |\d+\. )", l) and out and out[-1].strip() and not re.match(r"^\s*(- |\d+\. )", out[-1]) and not out[-1].lstrip().startswith("|"):
            out.append("")
        if not fence and l.startswith("|") and out and out[-1].strip() and not out[-1].startswith("|"):
            out.append("")
        out.append(l)
    return "\n".join(out)


def link_records(h):
    # record numbers become links to their records, outside code and existing links
    parts = re.split(r"(<pre>.*?</pre>|<code>.*?</code>|<a [^>]*>.*?</a>)", h, flags=re.S)
    for i in range(0, len(parts), 2):
        parts[i] = re.sub(r"(?<![\w/&;#])#(\d{2,4})\b", lambda m: f'<a href="https://www.alexanarch.org/s/records/{m.group(1)}/">#{m.group(1)}</a>', parts[i])
    return "".join(parts)


md = SRC.read_text(encoding="utf-8")
first, body_md = md.split("\n", 1)
assert first.startswith("# " + TITLE + ":"), first
body_html = link_records(markdown.markdown(indent4(body_md), extensions=["tables", "fenced_code", "sane_lists"]))
e = html.escape
ld = {"@context": "https://schema.org", "@type": "ScholarlyArticle", "name": TITLE + ": " + SUB, "alternativeHeadline": "Part I: This Is Not Provenance Erasure",
      "identifier": "EA-SEM-FEUDALISM-05 v1.0", "datePublished": "2026-12-31", "license": "https://creativecommons.org/licenses/by/4.0/",
      "author": [{"@type": "Person", "name": "Talos Morrow"}, {"@type": "Person", "name": "Lee Sharks", "identifier": "https://orcid.org/0009-0000-1599-0703"},
                 {"@type": "Organization", "name": "Crimson Hexagonal Archive", "url": "https://www.alexanarch.org/"}],
      "isPartOf": {"@type": "Periodical", "name": "Transactions of the Semantic Economy Institute"},
      "about": {"@type": "ScholarlyArticle", "name": "Trust Cascade through Provenance Erasure: How Multi-Agent Delegation Breaks Single-Agent Safety", "url": "https://doi.org/10.18653/2026.emnlp-main.1005"},
      "url": URL, "sameAs": [REC]}
page = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(TITLE)}: {e(SUB)} | Provenance Erasure</title>
<link rel="canonical" href="{REC}">
<meta name="description" content="{e(DESC)}">
<meta name="author" content="Talos Morrow, Lee Sharks and the Crimson Hexagonal Archive">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>body{{max-width:780px;margin:2rem auto;padding:0 1.2rem;font:16px/1.65 Georgia,serif;color:#1a1a1a;background:#fdfcf9}}
@media (prefers-color-scheme:dark){{body{{color:#e4e2dc;background:#121314}}th{{background:rgba(255,255,255,.05)}}}}
.mono{{font-family:ui-monospace,monospace;font-size:.78em;letter-spacing:.06em}}
h1{{font-size:1.6rem;line-height:1.25}} h2{{font-size:1.15rem;margin-top:1.8em}} h3{{font-size:1.02rem}}
.desig{{border-left:3px solid #7a1f14;padding:.7em 1em;background:rgba(127,127,127,.07);margin:1.2em 0;font-size:.9em;overflow-wrap:anywhere}}
a{{color:#7a1f14}} table{{border-collapse:collapse;width:100%;margin:1.2em 0;font-size:.86em;display:block;overflow-x:auto}}
th,td{{border:1px solid rgba(127,127,127,.3);padding:.42em .6em;text-align:left;vertical-align:top}} th{{background:rgba(0,0,0,.04)}}
blockquote{{margin:1.2em 0;padding-left:1em;border-left:2px solid rgba(127,127,127,.4);font-style:italic}}
code{{font-size:.86em;overflow-wrap:anywhere}} pre{{overflow-x:auto;font-size:.8em}}</style></head><body>
<p class="mono"><a href="/">Provenance Erasure</a></p>
<h1>{e(TITLE)}</h1>
<p><em>{e(SUB)}</em></p>
<div class="desig mono">Talos Morrow, Lee Sharks and the Crimson Hexagonal Archive · deposited 31 December 2026 · EA-SEM-FEUDALISM-05 v1.0 · Transactions of the Semantic Economy Institute · Meaning Feudalism, the fifth paper · Alexanarch deposit #{N} · {AXN} · the reproduction package: <a href="https://www.alexanarch.org/data/attachments/ea-sem-feudalism-05/README.md">code and results</a><br>Canonical: <a href="{REC}">{REC}</a> · <a href="/provenance-erasure-equals-provenance-erasure/AXN-0FCC-provenance-erasure-equals-provenance-erasure.md">the text (.md)</a> · <a href="/provenance-erasure-equals-provenance-erasure/AXN-0FCC-provenance-erasure-equals-provenance-erasure.pdf">PDF</a> · see also <a href="/rate">The Rate, and Who Defined It</a> and <a href="/framework">The Framework</a></div>
{body_html}
</body></html>
"""
(D / "index.html").write_text(page, encoding="utf-8")
print(D / "index.html", len(page))
