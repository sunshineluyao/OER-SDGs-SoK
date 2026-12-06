"""Rebuild the citation audit from the editable report and its frozen source observations."""
import argparse
import csv
import json
import re
from collections import Counter, defaultdict
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
R = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
CITATION = re.compile(r"\[(\d+(?:\s*,\s*\d+)*)\]")

def text(node):
    return "".join(t.text or "" for t in node.iter(W+"t"))

def audit(root, output):
    sources = json.loads((root/"data/references_numbered.json").read_text())
    observations = {row["key"]: row for row in json.loads((root/"data/citation-observations.json").read_text())}
    if len(sources) != len(observations) or set(observations) != {row["key"] for row in sources}:
        raise ValueError("The bibliography and frozen source observations differ")
    routes = {row["key"]: row for row in json.loads((root/"data/source-route-observations.json").read_text())}
    if set(routes) != set(observations): raise ValueError("Source-access records and bibliography differ")
    body = ET.parse(root/"manuscript/word/document.xml").getroot().find(W+"body")
    rels = {el.get("Id"):el.get("Target") for el in ET.parse(root/"manuscript/word/_rels/document.xml.rels").getroot()}
    occurrences = Counter()
    locations = defaultdict(list)
    linked = Counter()
    bibliography = {}
    stage_count = 0
    heading = "Front matter"
    caption = ""
    for block in body:
        if block.tag not in (W+"p",W+"tbl"):
            continue
        value = text(block)
        stage = re.match(r"^([1-8]\. [^.]+\.) ",value) if block.tag==W+"p" else None
        if stage:
            bold=[]
            for run in block.iter(W+"r"):
                weight=run.find(W+"rPr/"+W+"b")
                if weight is not None and weight.get(W+"val","1") not in ("0","false","off"):
                    bold.append(text(run))
            if "".join(bold)!=stage[1]:
                raise ValueError("Run-in heading has inconsistent bold styling: "+stage[1])
            stage_count+=1
        identifiers = [b.get(W+"name","") for b in block.iter(W+"bookmarkStart")]
        ref = next((i for i in identifiers if re.fullmatch(r"ref_\d+",i)),None)
        if ref:
            num = int(ref[4:])
            if num in bibliography or not value.startswith("["+str(num)+"]"):
                raise ValueError(f"Bibliography label {num} disagrees with its bookmark")
            links = [rels[h.get(R+"id")] for h in block.iter(W+"hyperlink") if h.get(R+"id")]
            bibliography[num] = links
            continue
        if any(name.startswith("section_") or name=="ighe_appendix" for name in identifiers):
            heading = value
        if value.startswith("Table ") and re.match(r"^Table [A-H]?\d+[a-z]?\s",value) and len(value)<135:
            caption=value.split(" ",2)[0]+" "+value.split(" ",2)[1]
        where = caption if block.tag==W+"tbl" and caption else heading
        for par in ([block] if block.tag==W+"p" else list(block.iter(W+"p"))):
            declared = [int(v) for mat in CITATION.finditer(text(par)) for v in re.findall(r"\d+",mat.group(1))]
            targets = []
            for hyper in par.iter(W+"hyperlink"):
                anchor = hyper.get(W+"anchor","")
                if anchor.startswith("ref_"):
                    num=int(anchor[4:])
                    if text(hyper)!=str(num):raise ValueError("Citation number differs from its click target")
                    targets.append(num)
            if declared!=targets:raise ValueError(f"Broken or unlinked citation in {where}: {declared}, {targets}")
            occurrences.update(declared)
            linked.update(targets)
            for num in set(declared):
                if where not in locations[num]:locations[num].append(where)
    if stage_count!=8:raise ValueError("Eight formatted production stages must be present")
    if set(bibliography)!=set(occurrences) or Counter(occurrences)!=Counter(linked):
        raise ValueError("A reference is orphaned or a link target is missing")
    with (root/"analysis/ighe_doi_comparison.csv").open(newline="") as stream:
        concordance = {row["publisher_url"]:row for row in csv.DictReader(stream)}
    rows=[]
    for s in sources:
        n=s["number"];o=observations[s["key"]]
        route=routes[s["key"]]
        if route["cited_address"]["evidence_url"] != s["url"] or route["evidence_address"]["evidence_url"] != o["evidence_url"]:
            raise ValueError(f"Source route differs from the citation or evidence record for {n}")
        registration=route.get("identifier_metadata",{})
        if s["url"].startswith("https://doi.org/"):
            identifier=s["url"].removeprefix("https://doi.org/").casefold()
            allowed={registration.get("doi","").casefold(),registration.get("equivalent_publisher_identifier","").casefold()}
            if identifier not in allowed or not registration.get("title"):
                raise ValueError(f"Missing or inconsistent DOI identity for {n}")
        destinations=bibliography.get(n,[])
        if not destinations or destinations[0]!=s["url"]:
            raise ValueError(f"Bibliography destination differs for reference {n}")
        if destinations[1:]:
            extra=concordance.get(s["url"],{})
            if extra.get("agreement")!="matches" or destinations[1:]!=["https://doi.org/"+extra["registered_doi_for_this_title"]]:
                raise ValueError(f"Supplementary DOI differs for reference {n}")
        rows.append(dict(number=n,key=s["key"],author=s["author"],year=s["year"],title=s["title"],source_type=s["kind"],
            cited_occurrences=occurrences[n],locations=" | ".join(locations[n]),evidence_locator=s["locator"],
            interpretation_limit=s["interpretation_limit"],cited_url=s["url"],verification_route=o["verification_route"],
            observed_title=o["observed_title"],evidence_url=o["evidence_url"],registered_year=o["observed_year"],
            first_registered_author=o["first_registered_author"],retrieval=o["retrieval"],verification_note=o["verification_note"],checked="2026-12-06",
            cited_http=route["cited_address"]["status"],evidence_http=route["evidence_address"]["status"],
            live_evidence_title=route["evidence_address"].get("observed_title",""),identifier_route=route.get("identifier_metadata",{}).get("route",""),
            registered_identifier=route.get("identifier_metadata",{}).get("doi",""),registration_title=route.get("identifier_metadata",{}).get("title",""),
            source_check=route.get("claim_check","Source identity and locator recorded. No separate claim-level check in this pass."),
            record_note=route.get("date_note",route.get("identity_note",""))))
    output.parent.mkdir(parents=True,exist_ok=True)
    with output.open("w",newline="",encoding="utf-8") as f:
        writer=csv.DictWriter(f,fieldnames=rows[0].keys());writer.writeheader();writer.writerows(rows)
    print(f"Verified {len(rows)} numbered entries and {sum(occurrences.values())} individually linked in-text and table citations.")

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path,default=ROOT/"build/citation-audit.csv")
    audit(ROOT,parser.parse_args().out)
