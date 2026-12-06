"""Check the frozen geography and optionally compare its city points with GeoNames."""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path
from urllib.request import urlopen
from zipfile import ZipFile

ROOT=Path(__file__).resolve().parents[1]
CITIES='https://download.geonames.org/export/dump/cities15000.zip'

def verify(root=ROOT,refresh=False):
    facts=root/'data'; assignments=json.loads((facts/'atlas-locations.json').read_text())
    places=assignments['places']; communities=assignments['unlocated']
    with (root/'analysis/venue_clusters.csv').open(newline='') as f: venues={r['media']:r for r in csv.DictReader(f)}
    with (root/'analysis/rights_taxonomy.csv').open(newline='') as f: disciplines={r['category'] for r in csv.DictReader(f) if r['axis']=='Discipline'}
    if {p['media'] for p in places+communities}!=set(venues) or any(p['discipline'] not in disciplines for p in places+communities):
        raise ValueError('Geographic and international entries must use the published taxonomy.')
    if len(places)!=8 or len({p['country'] for p in places})!=7 or len(communities)!=5:
        raise ValueError('Unexpected map coverage.')
    for p in places:
        if p['practice_url'] not in venues[p['media']]['source_urls'].split(' | ') or not(-90<=p['lat']<=90 and -180<=p['lon']<=180):
            raise ValueError('Check practice source or coordinate for '+p['name'])
    land=json.loads((facts/'map-basemap.json').read_text())
    if hashlib.sha256((root/'space/data/world-land.geojson').read_bytes()).hexdigest()!=land['sha256']:
        raise ValueError('Bundled Natural Earth outline differs from the source receipt.')
    if refresh:
        with ZipFile(io.BytesIO(urlopen(CITIES,timeout=45).read())) as archive:
            ids={p['coordinate_url'].rstrip('/').split('/')[-1]:p for p in places}
            for row in csv.reader(io.TextIOWrapper(archive.open('cities15000.txt'),encoding='utf8'),delimiter='\t'):
                if row[0] in ids:
                    p=ids.pop(row[0]);live=(round(float(row[4]),2),round(float(row[5]),2))
                    if live!=(p['lat'],p['lon']):raise ValueError(f"Coordinate changed for {p['city']}: {live}")
            if ids:raise ValueError('Missing GeoNames entries: '+', '.join(ids))
    print('Verified eight city examples, seven countries, five international examples and the bundled world outline.')

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--refresh',action='store_true');verify(refresh=ap.parse_args().refresh)
