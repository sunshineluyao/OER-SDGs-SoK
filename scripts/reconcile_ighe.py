"""Join registry titles to the publisher's DOI display without overwriting either record."""
import argparse, csv, json, re
from difflib import SequenceMatcher
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]

def normalize(text):
    return " ".join(re.findall(r"\w+",text.casefold()))

def reconcile(queried, output):
    pages=json.loads((queried/"publisher-ighe.json").read_text())
    registry={r["doi"].lower():r for r in json.loads((queried/"crossref-ighe.json").read_text())}
    matched=json.loads((queried/"ighe-title-matches.json").read_text())
    records=[]
    for pg in pages:
        displayed=pg["publisher_displayed_doi"]
        registration=registry[matched[pg["source_key"]].lower()]
        family=pg["author"].split(",")[0].casefold()
        if not any(family in name.casefold() for name in registration["authors"]):
            raise ValueError("Review registry author for "+pg["title"])
        similarity=SequenceMatcher(None,normalize(pg["title"]),normalize(registration["title"])).ratio()
        if similarity < .76: raise ValueError("Review registry title for "+pg["title"])
        at_display=registry[displayed.lower()]
        fields=("source_key","topic","author","title","publisher_url","publisher_displayed_doi")
        row={k:pg[k] for k in fields}
        row.update(registered_doi_for_this_title=registration["doi"],registered_title_at_displayed_doi=at_display["title"],registered_url_at_displayed_doi=at_display["destination"],agreement="matches" if displayed.lower()==registration["doi"].lower() else "title and author conflict",decision=pg["decision"],proposed_observation=pg["proposed_observation"],as_of=pg["as_of"])
        records.append(row)
    with output.open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(records[0]));w.writeheader();w.writerows(records)
    return records
if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument("--input",type=Path,default=ROOT/"data/queried");parser.add_argument("--out",type=Path,required=True)
    args=parser.parse_args();args.out.parent.mkdir(parents=True,exist_ok=True);reconcile(args.input,args.out)
