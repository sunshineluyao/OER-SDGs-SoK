"""Request fresh evidence URLs and retain only bibliographic observations, outside the frozen release."""
import argparse
import csv
import hashlib
import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
MAX_BYTES = 4 * 1024 * 1024

class PageTitle(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_title = False
        self.parts = []
    def handle_starttag(self, tag, attrs):
        if tag == "title":self.in_title = True
    def handle_endtag(self, tag):
        if tag == "title":self.in_title = False
    def handle_data(self, data):
        if self.in_title:self.parts.append(data)

def observed_title(data, mime):
    if mime == "application/json" or mime.endswith("+json"):
        record = json.loads(data)
        crossref = record.get("message", {})
        if isinstance(crossref,dict) and crossref.get("title"):
            return crossref["title"][0]
        attributes = record.get("data", {})
        if isinstance(attributes,dict):
            titles = attributes.get("attributes", {}).get("titles", [])
            if titles:return titles[0].get("title","")
        return record.get("title",record.get("name",""))
    if "html" in mime:
        parser = PageTitle()
        parser.feed(data.decode("utf-8",errors="replace"))
        return " ".join("".join(parser.parts).split())
    return ""

def request_record(row):
    url=row["evidence_url"]
    result=dict(key=row["key"],evidence_url=url,checked_utc=datetime.now(timezone.utc).isoformat(timespec="seconds"))
    try:
        with urlopen(Request(url,headers={"User-Agent":"IGHE OER bibliography/1.1"}),timeout=20) as response:
            payload=response.read(MAX_BYTES+1)
            mime=response.headers.get_content_type()
            partial=len(payload)>MAX_BYTES
            raw=payload[:MAX_BYTES]
            result.update(status=response.status,final_url=response.url,content_type=mime,
                          bytes_hashed=len(raw),hash_scope="first 4 MiB" if partial else "complete response",
                          sha256=hashlib.sha256(raw).hexdigest())
            result["observed_title"]=observed_title(raw,mime)[:400] if not partial or "html" in mime else ""
    except (OSError,ValueError) as error:
        result["status"]=error.code if isinstance(error,HTTPError) else "unavailable"
        result["error"]=str(error)
    return result

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    selection=parser.add_mutually_exclusive_group(required=True)
    selection.add_argument("--key",action="append",help="Source key to check. Repeat for additional sources.")
    selection.add_argument("--all",action="store_true",help="Check all source-specific evidence URLs.")
    parser.add_argument("--out",type=Path,required=True,help="A new JSON file for these live observations.")
    args=parser.parse_args()
    with (ROOT/"docs/citation-audit.csv").open(newline="") as stream:references=list(csv.DictReader(stream))
    if args.key:
        unknown=set(args.key)-{r["key"] for r in references}
        if unknown:parser.error("Unknown source keys: "+", ".join(sorted(unknown)))
        references=[r for r in references if r["key"] in args.key]
    args.out.parent.mkdir(parents=True,exist_ok=True)
    if args.out.exists():parser.error("Select a new output file to preserve the earlier observations.")
    with ThreadPoolExecutor(max_workers=4) as workers:observations=list(workers.map(request_record,references))
    with args.out.open("x",encoding="utf-8") as stream:
        json.dump(observations,stream,ensure_ascii=False,indent=2);stream.write("\n")
    print(f"{len(observations)} observations in {args.out}. HTTP and access outcomes: {dict(Counter(o['status'] for o in observations))}")

if __name__=="__main__":
    main()
