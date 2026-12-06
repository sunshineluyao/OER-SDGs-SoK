"""Rebuild the standalone vector icons at their illustrated sizes and colors."""
from scene import Scene,HERE,BLUE,TEAL,PURPLE,xmlsave
def main():
    out=HERE/'svg-icons';out.mkdir(exist_ok=True)
    colors={'notebook':BLUE,'pencil':TEAL,'folder':TEAL,'link':PURPLE,'file-text':BLUE,'computer':TEAL,'chart':BLUE}
    for name,hue in colors.items():
        sc=Scene(name,100,100,'3dicons V1 '+name,'Seven projected vector tones adapted from the CC0 color render.')
        sc.svg.remove(sc.svg.find('rect'));sc.icon(name,0,0,100,hue);xmlsave(sc.svg,out/(name+'.svg'))
if __name__=='__main__':main()
