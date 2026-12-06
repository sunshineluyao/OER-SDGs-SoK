"""Recover editable color contours from the licensed 3dicons V1 color renders."""
from pathlib import Path
import argparse, hashlib, json
import numpy as np
from PIL import Image, ImageFilter
import contourpy

def simplify(points, tolerance=0.42):
    if len(points) < 4: return points
    a,b=points[0],points[-1]
    v=b-a
    h=np.clip(((points-a)@v)/max(1e-10,float(v@v)),0,1)
    distances=np.linalg.norm(points-a-h[:,None]*v,axis=1)
    k=int(np.argmax(distances))
    if distances[k]<=tolerance: return points[[0,-1]]
    return np.concatenate((simplify(points[:k+1],tolerance)[:-1],simplify(points[k:],tolerance)))

def contour(field):
    cg=contourpy.contour_generator(z=field, fill_type='OuterOffset', corner_mask=False)
    polys, offsets=cg.filled(0.0,1e5); rings=[]
    for pts,offs in zip(polys,offsets):
        for a,b in zip(offs,offs[1:]):
            ring=pts[a:b]
            area=abs(np.sum(ring[:-1,0]*ring[1:,1]-ring[1:,0]*ring[:-1,1]))/2
            if area<3:continue
            rr=simplify(ring)
            if len(rr)>=4:rings.append([[round(float(x),2),round(float(y),2)] for x,y in rr[:-1]])
    return rings

def trace(raw):
    im=Image.open(raw).convert('RGBA')
    crop=im.getchannel('A').point(lambda n:255 if n>130 else 0).getbbox()
    im=im.crop(crop);im.thumbnail((92,92),Image.Resampling.LANCZOS)
    canvas=Image.new('RGBA',(100,100));canvas.paste(im,((100-im.width)//2,(100-im.height)//2))
    a=np.asarray(canvas,dtype=float)/255
    alpha=a[:,:,3];lum=a[:,:,:3]@np.array([.2126,.7152,.0722])
    # Work from the silhouette inward. Occlusion and directional light survive recoloring.
    visible=alpha>.54; thresholds=np.quantile(lum[visible],[.12,.29,.46,.63,.79,.93])
    mask=alpha-.49
    layers=[contour(mask)]+[contour(np.minimum(mask,lum-v)) for v in thresholds]
    return {'sha256':hashlib.sha256(Path(raw).read_bytes()).hexdigest(),'box':[0,0,100,100],'layers':layers}

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('originals',type=Path);p.add_argument('assets',type=Path);args=p.parse_args()
    args.assets.mkdir(exist_ok=True,parents=True)
    for f in sorted(args.originals.glob('*.png')):(args.assets/(f.stem+'.json')).write_text(json.dumps(trace(f),separators=(',',':'))+'\n')
