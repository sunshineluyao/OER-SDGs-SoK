"""Apply the visual edition's editable Word table styling to an existing report XML tree."""
from lxml import etree as LX
from tables import table_data
W='http://schemas.openxmlformats.org/wordprocessingml/2006/main'
def q(k):return '{'+W+'}'+k
def get(e,k):
    c=e.find(q(k))
    if c is None:c=LX.SubElement(e,q(k))
    return c
def props(e,k,**attrs):
    node=get(e,k)
    for a,v in attrs.items():node.set(q(a),str(v))
    return node
def edit_tables(doc):
    for table, spec in zip(doc.findall('.//'+q('body')+'/'+q('tbl')),table_data()):
        width=list(table.find(q('tblGrid')));total=sum(int(c.get(q('w'))) for c in width)
        new=[round(total*p) for p in spec['widths']];new[-1]+=total-sum(new)
        for col,wd in zip(width,new):col.set(q('w'),str(wd))
        pr=get(table,'tblPr');borders=get(pr,'tblBorders')
        for side in ('top','bottom','insideH','insideV','left','right'):
            on=side in ['top','bottom','insideH']
            props(borders,side,val='single' if on else 'nil',sz=12 if side=='top' else 8 if side=='bottom' else 4,color='006EB8' if side in ['top','bottom'] else 'CBD9DF')
        for side in ('top','bottom','left','right'):
            props(get(pr,'tblCellMar'),side,type='dxa',w=45 if side in ['top','bottom'] else 85)
        props(pr,'tblCaption',val='Table '+spec['id']+' '+spec['title'])
        props(pr,'tblDescription',val='Columns are '+', '.join(spec['rows'][0])+'.')
        for i,r in enumerate(table.findall(q('tr'))):
            get(get(r,'trPr'),'cantSplit')
            if i==0:get(get(r,'trPr'),'tblHeader')
            for j,cell in enumerate(r.findall(q('tc'))):
                cp=get(cell,'tcPr');props(cp,'tcW',type='dxa',w=new[j]);props(cp,'vAlign',val='center')
                bg='EAF3F7' if i==0 else ('F0F6F9' if i%2 else 'E7F1F6') if j==0 else ('FFFFFF' if i%2 else 'F5F8FA')
                props(cp,'shd',val='clear',color='auto',fill=bg)
                if i==0:
                    bb=get(cp,'tcBorders')
                    if i==0:props(bb,'bottom',val='single',sz='8',color='006D68')
                for ru in cell.iter(q('r')):
                    rp=ru.find(q('rPr'))
                    if rp is None:rp=LX.Element(q('rPr'));ru.insert(0,rp)
                    link=ru.getparent().tag==q('hyperlink')
                    props(rp,'color',val='005C98' if link else '102538')
                    if i==0 or j==0:props(rp,'b',val=1)
                    if link:props(rp,'u',val='single')
