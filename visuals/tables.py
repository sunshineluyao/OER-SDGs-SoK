"""Draw each table from the exact same cell strings as the publication."""
from scene import *
from xml.etree import ElementTree as ET
def table_data():return json.loads((HERE/'data/tables.json').read_text())
def table(t):
    rows=t['rows'];widths=[round(v*1144) for v in t['widths']];widths[-1]+=1144-sum(widths)
    fs=18;step=23
    measured=[]
    for ri,row in enumerate(rows):
        rendered=[wrap(cell,wi-28,fs,ri==0 or j==0) for j,(cell,wi) in enumerate(zip(row,widths))]
        h=max(56,max(len(ls) for ls in rendered)*step+22)
        measured.append((rendered,h))
    total=126+sum(h for _,h in measured)+32
    s=Scene('Table-'+t['id'],1200,total,'Table '+t['id']+' '+t['title'],f"{len(rows)-1} data rows. Columns: "+', '.join(rows[0])+'.')
    s.rect(28,26,32,4,BLUE);s.rect(63,26,11,4,TEAL);s.rect(77,26,6,4,CORAL)
    s.text(28,56,'Table '+t['id'],18,True,BLUE);s.text(28,98,t['title'],30,True)
    y=122
    for ri,(lines,h) in enumerate(measured):
        x=28
        for j,(li,wi) in enumerate(zip(lines,widths)):
            header=ri==0
            bg=SURFACE if header else WHITE if ri%2 else LIGHT
            if j==0 and not header:bg=blend(BLUE,WHITE,.95) if ri%2 else blend(BLUE,WHITE,.92)
            # Each cell is a single native, editable diagrams.net text box.
            # SVG carries a live text line for each visual line.
            el(s.svg,'rect',x=x,y=y,width=wi,height=h,fill=bg)
            yy=y+(h-(len(li)-1)*step)/2+fs*.34
            for idx,line in enumerate(li):
                if line:el(s.svg,'text',x=x+12,y=num(yy+idx*step),fill=INK,**{'font-size':fs,'font-weight':'700' if header or j==0 else '400','font-family':'Liberation Sans, Arial, sans-serif'}).text=line
            # Explicit line breaks preserve the same wrapping in the desktop and browser editor.
            c=s.cell(f'shape=rectangle;rounded=0;html=0;align=left;verticalAlign=middle;whiteSpace=nowrap;overflow=visible;spacing=0;spacingLeft=12;spacingRight=12;fillColor={bg};strokeColor=none;fontSize={fs};fontFamily=Liberation Sans;fontStyle={int(header or j==0)};fontColor={INK};', '\n'.join(li),key=f'Row {ri+1}, column {j+1}')
            add_geometry(c,x,y,wi,h);x+=wi
        s.line([(28,y),(1172,y)],BLUE if ri==0 else RULE,3 if ri==0 else .8)
        if ri==0:s.line([(28,y+h),(1172,y+h)],DARK_TEAL,1.4)
        y+=h
    s.line([(28,y),(1172,y)],BLUE,2)
    return s
def tables():return [table(t) for t in table_data()]
