"""Prepare the local explorer from the same CSV and JSON records used by the paper."""
import csv
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as source:
        return list(csv.DictReader(source))

def build(destination, figure_dir):
    destination = Path(destination)
    a = ROOT / "analysis"
    facts = ROOT / "data"
    icons = ROOT / "visuals" / "icon-originals"
    for name in ("data", "icons", "figures"):
        (destination / name).mkdir(parents=True, exist_ok=True)
    registry = json.loads((facts / "references_numbered.json").read_text())
    payload = dict(taxonomy=rows(a/"rights_taxonomy.csv"), venues=rows(a/"venue_clusters.csv"), lab=rows(a/"ighe_doi_comparison.csv"), partners=rows(a/"ighe_contribution_links.csv"), agenda=rows(a/"open_question_crosswalk.csv"), questions=rows(a/"question_method_results.csv"), standards=rows(a/"standard_sources.csv"), references={r["key"]:{"venue":r["venue"],"url":r["url"]} for r in registry}, shots=[
        "0–6 s. A lesson travels. Its rights travel with it. A stack of three colored folios separates as a sunset comes into view.",
        "6–12 s. Four periods chart the development of open courseware, licensing and cooperation.",
        "12–18 s. One lesson can contain text, software and data with different permissions.",
        "18–24 s. A rotating globe represents the 12 media types, four disciplinary settings and four legal settings in the taxonomy.",
        "24–30 s. Six direct OER works and twelve adjacent works inform six future research priorities. The screen gives the public code repository."
    ])
    (destination/"atlas-data.js").write_text("window.OER_ATLAS = "+json.dumps(payload, ensure_ascii=False, separators=(",",":"))+";\n", encoding="utf-8")
    for p in icons.glob("*.svg"): shutil.copyfile(p, destination/"icons"/p.name)
    for name in ("rights_taxonomy","venue_clusters","ighe_doi_comparison"):
        shutil.copyfile(a/(name+".csv"),destination/"data"/(name+".csv"))
    shutil.copyfile(ROOT/"docs/citation-audit.csv",destination/"data/citation-audit.csv")
    for name in ("Graphical-abstract","Figure-G1","Figure-G2"):
        shutil.copyfile(Path(figure_dir)/(name+".svg"),destination/"figures"/(name+".svg"))

if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output",type=Path,default=ROOT/"space")
    p.add_argument("--figures",type=Path,default=ROOT/"build"/"visuals"/"figures")
    args=p.parse_args()
    build(args.output,args.figures)
