"""Rebuild results from the versioned observations. The default requires only Python 3."""
import argparse, csv, hashlib, json, shutil, subprocess, sys
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile
from reconcile_ighe import reconcile
from build_space_data import build as build_space
ROOT=Path(__file__).resolve().parents[1]
def sha(data):return hashlib.sha256(data).hexdigest()
def read_csv(p):
    with p.open(encoding="utf-8-sig",newline="") as f:return list(csv.DictReader(f))
def read_json(p):return json.loads(p.read_text(encoding="utf-8"))
def csv_file(p,rows):
    with p.open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def identical(a,b):
    if a.read_bytes()!=b.read_bytes():raise ValueError(f"Output differs from published file: {a.name}")
def require(condition,message):
    if not condition:raise ValueError(message)
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--full",action="store_true",help="Rebuild the SVGs, drawings, tables, paper, archives and Space data; requires installed rendering dependencies.")
    ap.add_argument("--out",type=Path,default=ROOT/"build")
    opt=ap.parse_args();out=opt.out.resolve()
    if out==ROOT or ROOT in out.parents and out.relative_to(ROOT).parts[0] in {"analysis","data","docs","reproduction","scripts","space","visuals","manuscript","film"}:
        raise SystemExit("Choose a dedicated output directory, such as build/.")
    derived=out/"analysis";derived.mkdir(parents=True,exist_ok=True)
    data=ROOT/"data";analysis=ROOT/"analysis"
    for line in (ROOT/"INPUTS.sha256").read_text().splitlines():
        h,relative=line.split("  ",1);require(sha((ROOT/relative).read_bytes())==h,"Input checksum: "+relative)
    refs=read_json(data/"references_numbered.json")
    require(len(refs)==len({r["key"] for r in refs})==194,"Reference identity")
    require([r["number"] for r in refs]==list(range(1,195)),"Reference sequence")
    subprocess.run([sys.executable,str(analysis/"reproduce_mappings.py"),"--out",str(derived)],check=True)
    reconcile(data/"queried",derived/"ighe_doi_comparison.csv")
    csv_file(derived/"rights_taxonomy.csv",read_json(data/"rights-taxonomy.json"))
    csv_file(derived/"venue_clusters.csv",read_json(data/"venue-clusters.json"))
    tables=read_json(ROOT/"visuals/data/tables.json");keys=["question","method_and_evidence","result"]
    csv_file(derived/"question_method_results.csv",[dict(zip(keys,r)) for r in tables[0]["rows"][1:]])
    for f in derived.glob("*.csv"):
        if (analysis/f.name).is_file():identical(f,analysis/f.name)
    cases=read_csv(data/"public_case_register.csv");works=read_csv(data/"evidence_use_matrix.csv")
    require(len(cases)==16 and len({r["format"] for r in cases})==8,"Case register")
    require(Counter(r["relation"] for r in works)=={"D":6,"A":12},"Evidence map population")
    rights=read_csv(derived/"rights_taxonomy.csv");venues=read_csv(derived/"venue_clusters.csv")
    require(Counter(r["axis"] for r in rights)=={"Media":12,"Discipline":4,"Jurisdiction":4},"Taxonomy axes")
    require({r["media"] for r in venues}=={r["category"] for r in rights if r["axis"]=="Media"},"Venue coverage")
    labs=read_csv(derived/"ighe_doi_comparison.csv");require(Counter(r["agreement"] for r in labs)=={"matches":4,"title and author conflict":2},"DOI concordance")
    require(len(tables)==21,"Native tables")
    for table in tables:
        with (ROOT/"visuals/table-data"/("Table-"+table["id"]+".csv")).open(newline="") as f:
            require(list(csv.reader(f))==table["rows"],"Table "+table["id"])
    from glossary import generate
    glossary_specs, glossary_markdown, glossary_html = generate(ROOT)
    require(tables[-len(glossary_specs):] == glossary_specs, "Glossary tables disagree with their sources")
    require(len(read_csv(data/"glossary.csv")) == 42 and len(glossary_specs) == 6, "Glossary coverage")
    require((ROOT/"docs/GLOSSARY.md").read_text() == glossary_markdown and (ROOT/"space/glossary.html").read_text() == glossary_html, "Glossary display")
    estimates = read_csv(data/"reported_effect_estimates.csv")
    require([(e["source_key"], e["outcome"], e["estimate"]) for e in estimates] == [
        ("CK19","Learning performance","0.01"), ("CK19","Course withdrawal","0.71"),
        ("TL23","Learning achievement","0.07"), ("TL25","Learning performance","0.10"),
        ("CP24","Course grade","0.17")], "Transcribed educational estimates")
    for row in read_csv(data/"asset_credits.csv"):
        collection=row["collection"];slug=row["asset"]
        if collection.startswith("3dicons"):
            paths=("originals/"+slug+".png","svg-icons/"+slug+".svg")
        elif collection.startswith("Fluent Emoji"):
            paths=("fluent-originals/"+slug+".svg","fluent-vectors/"+slug+".json")
        else:
            paths=("icon-originals/"+slug+".svg","icon-vectors/"+slug+".json")
        for field,path in zip(("original_sha256","vector_sha256"),paths):
            require(sha((ROOT/"visuals"/path).read_bytes())==row[field],"Asset "+path)
    print("Verified 194 reference identities, 8 derived CSVs, 16 cases, 18 mapped works, 12 venue examples, 6 IGHE titles, 21 tables and 40 credited icons.")
    from check_map import verify as verify_map
    verify_map(ROOT)
    from check_citations import audit
    audit(ROOT,out/"citation-audit.csv")
    identical(out/"citation-audit.csv",ROOT/"docs/citation-audit.csv")
    if not opt.full:return
    from build_packages import build as package
    from build_report import build as report
    import fitz
    art=out/"visuals";pub=out/"publication";pub.mkdir(exist_ok=True)
    subprocess.run([sys.executable,str(ROOT/"visuals/build.py"),"--output",str(art),"--pdf"],check=True)
    for rel,expected in read_json(ROOT/"docs/expected-vectors.json").items():
        path=art/rel;require(sha(path.read_bytes())==expected,"Vector regression: "+rel)
        if path.suffix==".svg":
            doc=ET.parse(path);require(not any(x.tag.rsplit("}",1)[-1] in ("image","foreignObject") for x in doc.iter()),"Raster element: "+rel)
    require(len(ET.parse(art/"IGHE-OER-Visuals.drawio").getroot().findall("diagram"))==30,"Combined drawing pages")
    package(pub,art,derived);report(pub,art)
    from build_reader_pdfs import build as reader_pdfs
    reader_pdfs(pub)
    site=out/"space";shutil.copytree(ROOT/"space",site,dirs_exist_ok=True);build_space(site,art/"figures");identical(site/"atlas-data.js",ROOT/"space/atlas-data.js")
    cname="IGHE-OER-Companion.zip"
    for p in pub.glob("*.zip"):
        with ZipFile(p) as z:
            require(z.testzip() is None,"ZIP check: "+p.name)
            for line in z.read("SHA256SUMS.txt").decode().splitlines():
                h,n=line.split("  ",1);require(sha(z.read(n))==h,"Archive checksum: "+n)
    with fitz.open(pub/"IGHE-OER-Ecosystem-Publication.pdf") as pdf:
        require(pdf.embfile_get(cname)==(pub/cname).read_bytes(),"Embedded companion")
        actual=[sha(" ".join(pg.get_text().split()).encode()) for pg in pdf]
        expected=read_json(ROOT/"docs/expected-pages.json")
        require(len(actual)==len(expected),"Page count differs. Verify fonts and LibreOffice before comparing output.")
        if actual!=expected:
            differences=[i+1 for i,(a,b) in enumerate(zip(actual,expected)) if a!=b]
            raise ValueError("Text or pagination differs on printed PDF pages "+str(differences)+". Check the release's renderer and fonts.")
        require(not any(pg.get_images() for pg in pdf),"PDF contains unexpected raster graphics")
    print("Rebuilt 9 figures, 21 tables, 30 diagrams.net pages, a report with its embedded companion, and the interactive Space. All page-text fingerprints match.")
if __name__=="__main__":main()
