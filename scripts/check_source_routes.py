"""Check cited addresses and DOI metadata. These observations do not establish claim support."""
import argparse
import hashlib
import html
import json
import re
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit
from urllib.request import Request, urlopen

from refresh_citations import request_record

ROOT = Path(__file__).resolve().parents[1]

def registry(doi):
    url = "https://api.crossref.org/works/" + quote(doi, safe="/")
    try:
        with urlopen(Request(url, headers={"User-Agent": "IGHE-OER-reference-audit/1.0"}), timeout=18) as response:
            raw = response.read()
        item = json.loads(raw)["message"]
        dates = {key: item[key]["date-parts"][0] for key in ("published", "published-print", "published-online", "issued") if item.get(key, {}).get("date-parts")}
        names = [a.get("family", a.get("name", "")) for a in item.get("author", [])]
        updates = {k: item[k] for k in ("update-to", "updated-by", "relation") if item.get(k)}
        return {"route": url, "doi": item["DOI"], "title": html.unescape(re.sub("<[^>]+>", "", next(iter(item.get("title", [])), ""))), "dates": dates, "authors": names, "container": item.get("container-title", []), "reported_relations": updates, "response_sha256": hashlib.sha256(raw).hexdigest()}
    except (OSError, ValueError, KeyError) as error:
        if doi.casefold().startswith("10.5281/"):
            alternate = "https://api.datacite.org/dois/" + quote(doi, safe="/")
        else:
            alternate = "https://api.openalex.org/works/https://doi.org/" + quote(doi, safe="/")
        try:
            with urlopen(Request(alternate, headers={"User-Agent": "IGHE-OER-reference-audit/1.0"}), timeout=18) as response:
                raw = response.read()
            payload = json.loads(raw)
            if "data" in payload:
                attributes = payload["data"]["attributes"]
                title = attributes["titles"][0]["title"]
                identifier = attributes["doi"]
                authors = [person.get("familyName", person.get("name", "")) for person in attributes["creators"]]
                year = attributes["publicationYear"]
            else:
                title = payload["display_name"]
                identifier = payload["doi"].removeprefix("https://doi.org/")
                authors = [author["author"]["display_name"] for author in payload["authorships"]]
                year = payload["publication_year"]
            return {"route": alternate, "doi": identifier, "title": title, "dates": {"published": [year]},
                    "authors": authors, "response_sha256": hashlib.sha256(raw).hexdigest(), "first_route_outcome": str(error)}
        except (OSError, ValueError, KeyError) as fallback_error:
            return {"route": url, "error": str(error), "alternate_route": alternate, "alternate_outcome": str(fallback_error)}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", required=True, type=Path, help="New JSON file for dated observations")
    parser.add_argument("--evidence", type=Path, help="Reuse the output of refresh_citations.py --all for identical addresses")
    args = parser.parse_args()
    if args.out.exists(): parser.error("Choose a new output path.")
    refs = json.loads((ROOT / "data/references_numbered.json").read_text())
    cached = {r["evidence_url"]: r for r in json.loads(args.evidence.read_text())} if args.evidence else {}
    urls = sorted({r["url"] for r in refs}.difference(cached))
    dois = {r["key"]: unquote(urlsplit(r["url"]).path.lstrip("/")) for r in refs if urlsplit(r["url"]).hostname in ("doi.org", "dx.doi.org")}
    with ThreadPoolExecutor(max_workers=6) as pool:
        addresses = dict(cached)
        addresses.update(zip(urls, pool.map(lambda u: request_record({"key": "", "evidence_url": u}), urls)))
        unique = sorted(set(dois.values()))
        identifiers = dict(zip(unique, pool.map(registry, unique)))
    results = []
    for r in refs:
        source = dict(addresses[r["url"]])
        source.pop("key", None)
        results.append({"number": r["number"], "key": r["key"], "cited_address": source, "doi_registry": identifiers.get(dois.get(r["key"]))})
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("x", encoding="utf-8") as stream:
        json.dump({"completed_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"), "records": results}, stream, indent=2, ensure_ascii=False)
        stream.write("\n")
    print(f"Checked {len(results)} cited addresses and requested {len(identifiers)} distinct DOI records.")

if __name__ == "__main__":
    main()
