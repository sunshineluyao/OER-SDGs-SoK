"""Project the original Font Awesome paths into editable diagrams.net contours."""
from pathlib import Path
from xml.etree import ElementTree as E
import json,math
from svgpathtools import parse_path
base=Path(__file__).resolve().parent
def contours(src):
    root=E.parse(src).getroot()
    x,y,w,h=map(float,root.get('viewBox').split())
    scale=100/max(w,h);dx=(100-w*scale)/2;dy=(100-h*scale)/2
    rings=[]
    for shape in root.iter('{http://www.w3.org/2000/svg}path'):
        for sub in parse_path(shape.get('d')).continuous_subpaths():
            line=[]
            for seg in sub:
                count=1 if type(seg).__name__=='Line' else max(3,math.ceil(seg.length()/14))
                for k in range(count):
                    p=seg.point(k/count);line.append([round((p.real-x)*scale+dx,3),round((p.imag-y)*scale+dy,3)])
            if len(line)>2:rings.append(line)
    return rings
if __name__=='__main__':
    for f in sorted((base/'icon-originals').glob('*.svg')):
        (base/'icon-vectors'/(f.stem+'.json')).write_text(json.dumps(contours(f),separators=(',',':'))+'\n')
