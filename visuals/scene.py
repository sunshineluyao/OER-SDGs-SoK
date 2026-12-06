"""One scene, two vector outputs: SVG and native, uncompressed diagrams.net pages."""
import base64, copy, json, xml.etree.ElementTree as ET, zlib
from pathlib import Path
from urllib.parse import quote
from functools import lru_cache
from PIL import ImageFont
HERE=Path(__file__).resolve().parent
INK='#102538'; BLUE='#006EB8'; TEAL='#009E91'; PURPLE='#8D5EAB'; CORAL='#FF5A54'
BG='#FAFCFD'; SURFACE='#EAF3F7'; WHITE='#FFFFFF'; RULE='#C0D2DB'; MUTE='#405C6A'; DARK_TEAL='#006D68'; LIGHT='#F3F7F9'
def num(v):return str(round(float(v),3)).removesuffix('.0')
def blend(a,b,t):
    return '#'+''.join(f'{round(int(a[i:i+2],16)*(1-t)+int(b[i:i+2],16)*t):02x}' for i in (1,3,5))
def font(size,bold=False):
    return ImageFont.truetype(str(HERE/'fonts'/('LiberationSans-Bold.ttf' if bold else 'LiberationSans-Regular.ttf')),round(size*4))
font=lru_cache(None)(font)
def width(t,fs,b=False): return font(fs,b).getlength(t)/4
def wrap(t,limit,fs,b=False):
    lines=[]
    for para in t.split('\n'):
        ln=''
        for word in para.split():
            nxt=(ln+' '+word).strip()
            if ln and width(nxt,fs,b)>limit:lines.append(ln);ln=word
            else:ln=nxt
        lines.append(ln)
    return lines
def el(node,tag,**attrs):return ET.SubElement(node,tag,{k:str(v) for k,v in attrs.items()})
def xmlsave(tree,path):ET.ElementTree(tree).write(path,encoding='utf-8',xml_declaration=True)
def compressed(s):
    z=zlib.compressobj(9,zlib.DEFLATED,-15)
    raw=quote(s,safe="~()*!.'-").encode()
    return base64.b64encode(z.compress(raw)+z.flush()).decode()
def add_geometry(cell,x,y,w,h):
    return el(cell,'mxGeometry',x=num(x),y=num(y),width=num(w),height=num(h),**{'as':'geometry'})
class Scene:
    def __init__(self,name,w,h,title,description):
        self.name=name;self.w=w;self.h=h;self.title=title;self.description=description
        self.svg=ET.Element('svg',{'xmlns':'http://www.w3.org/2000/svg','width':str(w),'height':str(h),'viewBox':f'0 0 {w} {h}','role':'img','aria-labelledby':'title desc'})
        el(self.svg,'title',id='title').text=title;el(self.svg,'desc',id='desc').text=description
        self.page=ET.Element('diagram',{'id':name,'name':name.replace('-',' ')})
        mod=el(self.page,'mxGraphModel',dx=w,dy=h,grid='0',gridSize='10',guides='1',connect='1',arrows='1',fold='1',page='1',pageScale='1',pageWidth=w,pageHeight=h,math='0',shadow='0',background=WHITE)
        self.root=el(mod,'root');el(self.root,'mxCell',id='0');el(self.root,'mxCell',id='1',parent='0');self.i=0
        self.rect(0,0,w,h,WHITE,key='Paper')
    def cell(self,style,label='',edge=False,parent='1',key=None):
        self.i+=1
        c=el(self.root,'mxCell',id=f'c{self.i}',value=label,style=style,parent=parent,**({'edge':'1'} if edge else {'vertex':'1'}))
        if key:c.set('data-name',key)
        return c
    def rect(self,x,y,w,h,fill=WHITE,stroke='none',sw=1,rx=0,key=None):
        el(self.svg,'rect',x=num(x),y=num(y),width=num(w),height=num(h),fill=fill,stroke=stroke,**{'stroke-width':num(sw),'rx':num(rx)})
        c=self.cell(f'shape=rectangle;rounded={int(rx>0)};absoluteArcSize=1;arcSize={num(rx*2)};fillColor={fill};strokeColor={stroke};strokeWidth={num(sw)};',key=key)
        add_geometry(c,x,y,w,h);return c
    def oval(self,x,y,r,fill,stroke='none',sw=1):
        el(self.svg,'circle',cx=num(x),cy=num(y),r=num(r),fill=fill,stroke=stroke,**{'stroke-width':num(sw)})
        c=self.cell(f'shape=ellipse;fillColor={fill};strokeColor={stroke};strokeWidth={num(sw)};')
        add_geometry(c,x-r,y-r,2*r,2*r)
    def text(self,x,y,t,fs=18,b=False,col=INK,anchor='start'):
        if not t:return
        el(self.svg,'text',x=num(x),y=num(y),fill=col,**{'font-family':'Liberation Sans, Arial, sans-serif','font-size':num(fs),'font-weight':'700' if b else '400','text-anchor':anchor}).text=t
        tw=width(t,fs,b)+3; h=fs*1.22
        align={'start':'left','middle':'center','end':'right'}[anchor]
        c=self.cell(f'shape=text;html=0;align={align};verticalAlign=middle;whiteSpace=nowrap;overflow=visible;spacing=0;spacingTop=0;spacingLeft=0;spacingBottom=0;spacingRight=0;strokeColor=none;fillColor=none;fontFamily=Liberation Sans;fontSize={num(fs)};fontColor={col};fontStyle={int(b)};',t)
        x0={'start':x,'middle':x-tw/2,'end':x-tw}[anchor]
        add_geometry(c,x0,y-fs*.95,tw,h)
    def lines(self,x,y,lines,fs=18,b=False,col=INK,step=None,anchor='start'):
        if isinstance(lines,str):lines=lines.split('\n')
        for i,line in enumerate(lines):self.text(x,y+i*(step or fs*1.22),line,fs,b,col,anchor)
    def line(self,pts,col=RULE,sw=1,dash=None,arrow=False,key=None):
        points=' '.join(num(x)+','+num(y) for x,y in pts)
        at={'fill':'none','stroke':col,'stroke-width':num(sw),'stroke-linecap':'round','stroke-linejoin':'round'}
        if dash:at['stroke-dasharray']=' '.join(str(v) for v in dash)
        el(self.svg,'polyline',points=points,**at)
        c=self.cell(f'edgeStyle=none;rounded=0;curved=0;html=0;startArrow=none;endArrow=none;strokeColor={col};strokeWidth={num(sw)};dashed={int(bool(dash))};'+('fixDash=1;dashPattern='+' '.join(map(str,dash))+';' if dash else ''),edge=True,key=key)
        ge=el(c,'mxGeometry',relative='1',**{'as':'geometry'})
        for name,p in [('sourcePoint',pts[0]),('targetPoint',pts[-1])]:el(ge,'mxPoint',x=num(p[0]),y=num(p[1]),**{'as':name})
        if len(pts)>2:
            arr=el(ge,'Array',**{'as':'points'})
            for x,y in pts[1:-1]:el(arr,'mxPoint',x=num(x),y=num(y))
        if arrow:
            import math
            (ax,ay),(bx,by)=pts[-2:]; a=math.atan2(by-ay,bx-ax)
            side=5.2;length=9
            shape=[(bx,by),(bx-length*math.cos(a)+side*math.sin(a),by-length*math.sin(a)-side*math.cos(a)),(bx-length*math.cos(a)-side*math.sin(a),by-length*math.sin(a)+side*math.cos(a))]
            self.faces([shape],col)
    def faces(self,rings,fill,parent='1',loc=None,group=None):
        if not rings:return
        if loc is None:
            xs=[x for r in rings for x,y in r];ys=[y for r in rings for x,y in r]
            x,y=min(xs),min(ys);w=max(xs)-x;h=max(ys)-y
            if w<=0 or h<=0:return
            rings=[[(100*(a-x)/w,100*(b-y)/h) for a,b in r] for r in rings]
        else:x,y,w,h=loc
        cmds=['M'+' L'.join(num(a)+','+num(b) for a,b in r)+' Z' for r in rings]
        el(group if group is not None else self.svg,'path',d=' '.join(cmds),fill=fill,transform=f'translate({num(x)} {num(y)}) scale({num(w/100)} {num(h/100)})',**{'fill-rule':'nonzero'})
        st=ET.Element('shape',{'w':'100','h':'100','aspect':'variable','strokewidth':'inherit'})
        fg=el(st,'foreground');path=el(fg,'path')
        for r in rings:
            for j,(a,b) in enumerate(r):el(path,'move' if j==0 else 'line',x=num(a),y=num(b))
            el(path,'close')
        el(fg,'fill')
        style='shape=stencil('+compressed(ET.tostring(st,encoding='unicode'))+');fillColor='+fill+';strokeColor=none;'
        c=self.cell(style,parent=parent)
        add_geometry(c,0 if parent!='1' else x,0 if parent!='1' else y,w,h)
    def icon(self,slug,x,y,size,hue=BLUE):
        ar=json.loads((HERE/'assets'/(slug+'.json')).read_text())
        palette=[blend(INK,hue,.34),blend(INK,hue,.70),hue,blend(hue,WHITE,.23),blend(hue,WHITE,.44),blend(hue,WHITE,.67),blend(hue,WHITE,.86)]
        group=el(self.svg,'g',**{'aria-label':'3dicons V1 '+slug,'data-asset':slug})
        gc=self.cell('group;',key='3dicons V1 '+slug);add_geometry(gc,x,y,size,size)
        for rs,col in zip(ar['layers'],palette):
            self.faces(rs,col,parent=gc.get('id'),loc=(x,y,size,size),group=group)
    def export(self,out):
        out.mkdir(exist_ok=True,parents=True);xmlsave(self.svg,out/(self.name+'.svg'));write_drawio([self],out/(self.name+'.drawio'))
def write_drawio(scenes,path):
    root=ET.Element('mxfile',{'host':'app.diagrams.net','type':'device','compressed':'false'})
    for s in scenes:root.append(copy.deepcopy(s.page))
    xmlsave(root,path)
def top(s,title,subtitle):
    s.rect(24,22,43,5,BLUE);s.rect(70,22,15,5,TEAL);s.rect(88,22,7,5,CORAL)
    s.text(24,66,title,33,True);s.text(25,99,subtitle,19,False,MUTE)
