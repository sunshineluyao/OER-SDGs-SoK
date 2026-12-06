"""Generate Appendix H table data and both public reading guides from the sourced glossary."""
import argparse
import csv
import html
import json
from itertools import groupby
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def generate(root=ROOT):
    refs = {r["key"]: r for r in json.loads((root / "data/references_numbered.json").read_text())}
    with (root / "data/glossary.csv").open(newline="", encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))
    if len({r["term"].casefold() for r in rows}) != len(rows):
        raise ValueError("Duplicate glossary term")
    escape = html.escape
    intro = "Look up a term, see how it enters an educational decision and follow the source numbers to the underlying documents."
    md = ["# Glossary for readers", "", intro, ""]
    page = ['<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Glossary · OER Atlas</title><style>body{font:1rem/1.55 Arial,"Liberation Sans",sans-serif;color:#102538;max-width:72rem;margin:auto;padding:1.2rem}a{color:#005b91}th,td{padding:.6rem;text-align:left;vertical-align:top;border-bottom:1px solid #bdcbd0}thead{background:#eaf3f7}table{width:100%;border-collapse:collapse}div{overflow-x:auto}caption{text-align:left}main>a,td a{display:inline-block}nav a{display:inline-block;margin:.25rem 1rem .25rem 0}h2{margin-top:2rem}@media(max-width:42rem){thead{position:absolute;overflow:hidden;clip-path:inset(50%);width:1px;height:1px}tbody tr,tbody th,tbody td{display:block}tbody tr{margin:0 0 1.25rem;border-bottom:1px solid #bdcbd0}tbody th{background:#eaf3f7}tbody td{border:0}tbody td:last-child:before{content:"In this report";display:block;font-size:.85em;font-weight:bold;color:#365563}}</style><main><a href="index.html">Return to the OER Atlas</a><h1>Glossary for readers</h1><p>'+intro+'</p>']
    specs = []
    groups = [(category, list(items)) for category,items in groupby(rows,lambda r:r["category"])]
    if len(groups) != len({name for name,_ in groups}): raise ValueError("Glossary categories must be contiguous")
    page.append('<nav aria-label="Glossary categories">'+''.join(f'<a href="#H{i}">{escape(name)}</a>' for i,(name,_) in enumerate(groups,1))+'</nav>')
    for i,(name,items) in enumerate(groups,1):
        ident = f"H{i}"
        head = ["Term", "What it means", "How to use it in this report"]
        cells = [head]
        md.extend([f"## {name}", "", "| " + " | ".join(head) + " |", "| --- | --- | --- |"])
        page.append(f'<section id="{ident}"><h2>{escape(name)}</h2><div><table><thead><tr>'+''.join('<th scope="col">'+x+'</th>' for x in head)+'</tr></thead><tbody>')
        for item in items:
            term,definition,application = (item[k] for k in ("term","definition","application"))
            sources = [refs[k] for k in item["source_keys"].split()]
            if not sources: raise ValueError("Missing glossary source for "+term)
            nums = ", ".join(str(s["number"]) for s in sources)
            cells.append([term,definition,application+" ["+nums+"]"])
            links = ", ".join(f'[{s["number"]}]({s["url"]})' for s in sources)
            md.append(f"| {term} | {definition} | {application} {links} |")
            anchors = ", ".join(f'<a href="{escape(s["url"],quote=True)}" aria-label="Source {s["number"]}, {escape(s["title"],quote=True)}">{s["number"]}</a>' for s in sources)
            page.append(f'<tr><th scope="row">{escape(term)}</th><td>{escape(definition)}</td><td>{escape(application)} [{anchors}]</td></tr>')
        specs.append(dict(id=ident,title=name,widths=[.235,.375,.39],rows=cells))
        md.append("");page.append('</tbody></table></div></section>')
    return specs,"\n".join(md)+"\n","\n".join(page+['</main></html>',''])

def publish(root=ROOT):
    specs,md,page=generate(root)
    (root/"docs/GLOSSARY.md").write_text(md,encoding="utf-8")
    (root/"space/glossary.html").write_text(page,encoding="utf-8")
    table_file=root/"visuals/data/tables.json"
    tables=[t for t in json.loads(table_file.read_text()) if t["id"] not in {s["id"] for s in specs}]
    table_file.write_text(json.dumps(tables+specs,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    for spec in specs:
        with (root/"visuals/table-data"/f'Table-{spec["id"]}.csv').open("w",encoding="utf-8",newline="") as stream:csv.writer(stream).writerows(spec["rows"])

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.parse_args();publish()
