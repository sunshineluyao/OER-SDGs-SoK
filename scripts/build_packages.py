"""Assemble the three reproduction archives and the verified research companion."""
from hashlib import sha256
import json,shutil
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
ROOT=Path(__file__).resolve().parents[1]
def write_zip(path,entries):
    manifest="".join(f"{sha256(b).hexdigest()}  {n}\n" for n,b in sorted(entries.items())).encode()
    with ZipFile(path,"w",compression=ZIP_DEFLATED,compresslevel=9) as archive:
        for n,b in sorted(dict(entries,**{"SHA256SUMS.txt":manifest}).items()):
            info=ZipInfo(n,(2026,12,6,0,0,0));info.compress_type=ZIP_DEFLATED;info.external_attr=0o644<<16
            archive.writestr(info,b,compresslevel=9)
def build(out,art,derived):
    out.mkdir(parents=True,exist_ok=True)
    recipe=json.loads((ROOT/"reproduction/archives.json").read_text())
    for name,entries in recipe.items():
        content={}
        for dest,source in entries.items():
            area,rel=source.split("/",1)
            root={"root":ROOT,"derived":derived,"art":art,"output":out}[area]
            content[dest]=(root/rel).read_bytes()
        write_zip(out/name,content)
    shutil.copyfile(art/"IGHE-OER-Visuals.drawio",out/"IGHE-OER-Visuals.drawio")
