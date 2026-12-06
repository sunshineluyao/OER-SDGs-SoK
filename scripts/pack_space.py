"""Build a Space upload zip with the Space metadata and assets at the archive root."""
import argparse
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED, ZipInfo
ROOT=Path(__file__).resolve().parents[1]
if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out",type=Path,default=ROOT/"build/IGHE-OER-Hugging-Face-Space.zip")
    args=ap.parse_args();args.out.parent.mkdir(exist_ok=True,parents=True)
    with ZipFile(args.out,"w") as z:
        for f in sorted((ROOT/"space").rglob("*")):
            if f.is_file():
                p=ZipInfo(f.relative_to(ROOT/"space").as_posix(),(2026,12,6,0,0,0));p.compress_type=ZIP_DEFLATED;p.external_attr=0o644<<16;z.writestr(p,f.read_bytes(),compresslevel=9)
    print(args.out)
