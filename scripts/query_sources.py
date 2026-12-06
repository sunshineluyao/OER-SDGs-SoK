"""Print the frozen source catalog or refresh selected public records into a new directory."""
import argparse, csv, hashlib, json, re
from html import unescape
from pathlib import Path
from urllib.request import Request, urlopen
ROOT=Path(__file__).resolve().parents[1]
def get(url):
    with urlopen(Request(url,headers={"User-Agent":"OER-SDGs-SoK/1.0 (public research replication)","Accept":"*/*"}),timeout=30) as r:
        return r.read()
def save(path, value):
    path.write_text(json.dumps(value,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument("--key",help="Print the primary record for one stable key");ap.add_argument("--refresh",type=Path,help="Write fresh Crossref, IGHE and Gapminder observations to a new or empty directory")
    args=ap.parse_args();refs=json.loads((ROOT/"data/references_numbered.json").read_text())
    if args.key:
        chosen=[x for x in refs if x["key"]==args.key]
        if not chosen:raise SystemExit("Unrecognized source key")
        print(json.dumps(chosen[0],ensure_ascii=False,indent=2));return
    if not args.refresh:
        for r in refs:print(r["key"],r["url"],sep="\t")
        return
    out=args.refresh
    if out.exists() and any(out.iterdir()):raise SystemExit("Use an empty output directory to preserve earlier observations.")
    out.mkdir(parents=True,exist_ok=True)
    pages=json.loads((ROOT/"data/queried/publisher-ighe.json").read_text()); log=[];errors=[]
    def retrieve(key,url,process):
        try:
            raw=get(url);process(raw);log.append({"source":key,"url":url,"sha256_response":hashlib.sha256(raw).hexdigest(),"status":"retrieved"})
        except Exception as err:
            errors.append(key);log.append({"source":key,"url":url,"status":"failed","error":str(err)})
    def registry(raw):
        items=json.loads(raw)["message"]["items"]
        save(out/"crossref-ighe.json",[dict(doi=r["DOI"],title=r["title"][0],authors=[(a.get("given","")+" "+a.get("family","")).strip() for a in r.get("author",[])],destination=r["resource"]["primary"]["URL"]) for r in items])
    retrieve("CROSSIG","https://api.crossref.org/prefixes/10.67039/works?rows=100",registry)
    observed=[]
    for p in pages:
        def fields(raw,p=p):
            text=unescape(re.sub("<[^>]*>"," ",raw.decode("utf-8",errors="replace")))
            dois=re.findall(r"10\.67039/ighe\.gwr\.\d{3}",text,re.I)
            if not dois:raise ValueError("No publisher-displayed DOI found")
            observed.append(dict(source_key=p["source_key"],publisher_url=p["publisher_url"],observed_display_doi=dois[0]))
        retrieve(p["source_key"],p["publisher_url"],fields)
    save(out/"publisher-doi-observations.json",observed)
    source=json.loads((ROOT/"data/figure_2_provenance.json").read_text())
    retrieve("GAPDATA",source["source_url"],lambda raw:(out/source["input"]).write_bytes(raw))
    save(out/"retrieval-log.json",log)
    if errors:raise SystemExit("Partial refresh. See retrieval-log.json for "+", ".join(errors))
    print("Retrieved public records into",out)
if __name__=="__main__":main()
