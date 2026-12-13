"""Append the references added in the Applied Thermal Engineering rewrite (2026-12-13) to docs/literature/T-P4-6_references.bib from
their live Crossref records (no e-mail, no key), in the format of that file, and save the raw records next to it
(docs/literature/add_refs_20261213.json). Entries already in the .bib are skipped.

usage: python -I docs/literature/add_refs_20261213.py
"""
import json
import os
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
BIB = os.path.join(HERE, "T-P4-6_references.bib")
NEW = {  # key: (DOI, verification note); ATE rewrite 2026-12-13 (Elsevier abstracts not reachable: cited for title-level claims only)
    "Aristov2008New": ("10.1016/j.ijheatmasstransfer.2007.10.042", "status C: title and Crossref record (ATE rewrite 2026-12-13); cited for the method named in the title only"),
    "Glaznev2010Effect": ("10.1016/j.ijheatmasstransfer.2009.12.069", "status C: title and Crossref record (ATE rewrite 2026-12-13); cited for the effects named in the title only"),
    "Aristov2013Challenging": ("10.1016/j.applthermaleng.2011.09.003", "status C: title and Crossref record (ATE rewrite 2026-12-13); cited as a review of sorbents for adsorption heat transformation"),
    "Sapienza2014Dynamic": ("10.1016/j.apenergy.2013.09.005", "status C: title and Crossref record (ATE rewrite 2026-12-13); cited for the method named in the title only"),
    "Kim2017Water": ("10.1126/science.aam8743", "status B: abstract read (Semantic Scholar, ATE rewrite 2026-12-13)"),
}


def crossref(doi):
    req = urllib.request.Request("https://api.crossref.org/works/" + doi,
                                 headers={"User-Agent": "p4-reference-check/1.0", "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)["message"]


def tex(s):
    return s.replace("&", "\\&").replace("%", "\\%")


def entry(key, m, note):
    names = " and ".join(f"{a['family']}, {a['given']}" if a.get("given") else a.get("family", a.get("name", ""))
                         for a in m.get("author", []))
    year = (m.get("published-print") or m.get("published-online") or m.get("issued"))["date-parts"][0][0]
    f = [f"  author = {{{names}}}", f"  title = {{{{{tex(m['title'][0])}}}}}",
         f"  journal = {{{tex(m['container-title'][0])}}}", f"  year = {{{year}}}"]
    if m.get("volume"):
        f.append(f"  volume = {{{m['volume']}}}")
    if m.get("issue"):
        f.append(f"  number = {{{m['issue']}}}")
    page = m.get("page") or m.get("article-number")
    if page:
        f.append(f"  pages = {{{page.replace('-', '--')}}}")
    f += [f"  doi = {{{m['DOI']}}}", f"  note = {{Verification {note}}}"]
    return f"@article{{{key},\n" + ",\n".join(f) + "\n}\n"


def main():
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    bib = open(BIB, encoding="utf-8").read()
    raw, add = {}, []
    for key, (doi, note) in NEW.items():
        if "{" + key + "," in bib:
            print("skip (present):", key)
            continue
        m = crossref(doi)
        raw[key] = m
        add.append(entry(key, m, note))
        print(key, "|", m["title"][0][:70], "|", m["container-title"][0], m.get("volume"), m.get("page") or m.get("article-number"))
    if add:
        with open(BIB, "a", encoding="utf-8", newline="\n") as f:
            f.write("\n" + "\n".join(add))
        with open(os.path.join(HERE, "add_refs_20261213.json"), "w", encoding="utf-8", newline="\n") as f:
            # publishers' abstracts are not open metadata: the records are kept without them (2026-11-16)
            json.dump({k: {f2: v2 for f2, v2 in v.items() if f2 != "abstract"} if isinstance(v, dict) else v
                       for k, v in raw.items()}, f, indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
