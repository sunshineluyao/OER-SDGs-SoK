"""The graphical abstract, component rights guide, and two institutional contribution maps."""
from scene import *
from fluent import miniature
def fa(s,slug,x,y,size,color):
    rings=json.loads((HERE/'icon-vectors'/(slug+'.json')).read_text())
    group=el(s.svg,'g',**{'aria-label':slug,'data-asset':'fa-'+slug})
    parent=s.cell('group;',key='Font Awesome Free '+slug);add_geometry(parent,x,y,size,size)
    s.faces(rings,color,parent=parent.get('id'),loc=(x,y,size,size),group=group)
def header(s,eyebrow,t,sub):
    s.rect(28,22,42,5,BLUE);s.rect(73,22,17,5,TEAL);s.rect(93,22,8,5,CORAL)
    s.text(873,30,eyebrow,15.6,True,MUTE,'end');s.text(28,72,t,31,True);s.text(28,106,sub,18,False,MUTE)
def hero():
    s=Scene('Graphical-abstract',900,1120,'Where is open education headed?',
            'Three OER research questions with method type, disciplinary origin, findings and seven linked methods sources. A version-by-version framework relates innovation and computing to authority, stewardship and independent learning.')
    header(s,'GRAPHICAL ABSTRACT','Where is open education headed?',
           'Open educational resources (OER) can be shared and adapted across disciplines and borders.')
    s.rect(27,122,846,77,SURFACE);s.icon('notebook',38,128,62,BLUE)
    s.text(120,148,'Why now?',21,True,BLUE)
    s.lines(120,171,['With generative artificial intelligence (AI), teams can draft a version before a community',
                     'checks its rights, chooses what to adapt or tests what students can do on their own.'],17.5,step=20)
    s.text(28,237,'How has the OER ecosystem evolved, and what comes next',25.5,True)
    s.text(28,266,'for open education across disciplines and borders in the era of generative AI?',20.5,True)
    s.line([(28,284),(872,284)],RULE)
    s.text(39,312,'Research question',17.5,True)
    s.text(270,312,'Method and discipline',17.5,True)
    s.text(614,312,'Finding',17.5,True)
    rows=[
        (BLUE,'books',['How did the OER','ecosystem evolve?'],'Qualitative historical analysis',
         ['Compare four periods using temporal','bracketing and source criticism.'],
         ['Management and organizational history'],['[10, 11]'],
         ['Institutions widened sharing','from courses to software and','data. Technologies, licenses','and international cooperation','changed across four periods.']),
        (DARK_TEAL,'key',['How are multimedia','OER made and','maintained?'],'Qualitative comparative analysis',
         ['Test a framework against 16 records.','Build a taxonomy and compare laws','by the functions they serve.'],
         ['Health evidence synthesis, information','systems and comparative law'],['[13, 14, 16]'],
         ['Eight handoffs span design','to upkeep. The taxonomy','covers 12 media types, four','disciplinary settings and','four legal settings.']),
        (PURPLE,'magnifying-glass-tilted-left',['What remains open','for the future of','education?'],'Qualitative coding and quantitative counts',
         ['Code 18 works by topic and relevance.','Count studies within each category','to map evidence and gaps.'],
         ['Clinical epidemiology and policy evaluation'],['[20, 21]'],
         ['Six proposed studies address','reuse, learning, decision','authority, representation,','full costs and credible signs','of quality.'])
    ]
    for i,(col,icon,q,method,operation,field,refs,finding) in enumerate(rows):
        y=325+147*i
        s.rect(28,y,844,140,LIGHT if i%2==0 else WHITE);s.rect(28,y,4,140,col)
        miniature(s,icon,40,y+12,33,col)
        s.text(82,y+31,'RQ'+str(i+1)+'   '+refs[0],15,True,col)
        s.lines(47,y+70,q,17,True,step=21)
        s.text(270,y+24,method,16.1,True,col)
        s.lines(270,y+50,operation,15.8,step=18.3)
        field_y=y+112 if len(operation)==3 else y+98
        s.lines(270,field_y,field,15.3,True,step=17)
        s.lines(614,y+34,finding,16.3,step=20.5)
        if i<2:s.line([(602,y+133),(602,y+145)],col,1.7,arrow=True)
    s.line([(28,769),(872,769)],RULE)
    s.text(28,800,'Seminal interdisciplinary contribution',22.5,True)
    s.lines(28,827,['Follow a resource across versions to link innovation and distribution to rights,',
                    'community decisions and learning. Test whether faster release changes who decides,',
                    'what communities can sustain and what students can do independently.'],17.5,step=20)
    for i,(label,action,icon,col) in enumerate([
        ('Scholars','Compare versions','microscope',BLUE),
        ('Policy teams','Trace costs and authority','classical-building',DARK_TEAL),
        ('Teaching teams','Assess independent work','graduation-cap',PURPLE)]):
        x=28+i*284;s.rect(x,887,263,2.5,col);miniature(s,icon,x,895,39,col)
        s.text(x+45,908,label,16,True,col);s.text(x+45,930,action,15.5)
    s.line([(28,948),(872,948)],RULE);s.text(28,975,'Sources for the methods',18.5,True)
    def source(x,y,author,number,doi):
        label=author+' ['+str(number)+']';url='https://doi.org/'+doi
        s.text(x,y,label,15,False,BLUE)
        text_node=s.svg[-1];s.svg.remove(text_node)
        hyperlink=el(s.svg,'a',href=url,**{'{http://www.w3.org/1999/xlink}href':url,'data-method-ref':str(number)})
        hyperlink.append(text_node)
        cell=s.root[-1];s.root.remove(cell)
        obj=el(s.root,'object',id=cell.attrib.pop('id'),label=cell.attrib.pop('value'),link=url)
        obj.append(cell)
    venues=[(999,'RQ1','Academy of Management Review',BLUE),
            (1024,'RQ2','BMC Medical Research Methodology',DARK_TEAL),
            (1046,'','European Journal of Information Systems',DARK_TEAL),
            (1068,'','The Oxford Handbook of Comparative Law',DARK_TEAL),
            (1095,'RQ3','Journal of Clinical Epidemiology',PURPLE)]
    for y,num,venue,col in venues:
        s.text(29,y,num,14.5,True,col);s.text(81,y,venue,15.2,True)
    source(428,999,'Langley (1999)',11,'10.5465/amr.1999.2553248')
    source(636,999,'Rowlinson et al. (2014)',10,'10.5465/amr.2012.0203')
    source(428,1024,'Carroll et al. (2013)',14,'10.1186/1471-2288-13-37')
    source(428,1046,'Nickerson et al. (2013)',13,'10.1057/ejis.2012.26')
    source(428,1068,'Michaels (2019)',16,'10.1093/oxfordhb/9780198810230.013.11')
    source(428,1095,'Robinson et al. (2011)',20,'10.1016/j.jclinepi.2011.06.009')
    source(636,1095,'Snilstveit et al. (2016)',21,'10.1016/j.jclinepi.2016.05.015')
    return s
def taxonomy():
    s=Scene('Figure-2a',900,777,'What changes the permissions for reuse?','Twelve media types, four disciplinary contexts and four jurisdictions form independent axes. For each component identify the action and decision holder.')
    header(s,'MULTIMEDIA RIGHTS','What changes the permissions for reuse?','Choose a component, identify its stewards, then examine the planned use in its legal setting.')
    axes=json.loads((HERE/'data/rights-axes.json').read_text())
    names={'Books and chapters':'Books and chapters','Journal articles':'Journal articles','Conference papers':'Conference papers','Software and notebooks':'Code and notebooks','Datasets and databases':'Data and databases','AI models and weights':'Models and weights','Images and diagrams':'Images and diagrams','Audio and interviews':'Audio and interviews','Video and animation':'Video and animation','Interactive demos':'Interactive demos','Newsletters':'Newsletters','Public-facing articles':'Public-facing articles','Arts and humanities':'Arts and humanities','Social sciences and education':'Social science / education','Natural and health sciences':'Natural / health sciences','Computing and engineering':'Computing / engineering'}
    for y,tag,role,col,group in [(138,'01','Media or publication',BLUE,'media'),(414,'02','Disciplinary stewardship',DARK_TEAL,'disciplines'),(556,'03','Jurisdiction of the use',PURPLE,'jurisdictions')]:
        s.line([(28,y),(872,y)],col,2);s.text(30,y+32,tag,17,True,col);s.text(78,y+32,role,22,True)
        for i,(item,slug) in enumerate(axes[group]):
            j=i%4;line=i//4;x=28+j*214;yy=y+54+line*73
            s.rect(x,yy,200,58,LIGHT,rx=7);fa(s,slug,x+8,yy+13,30,col)
            s.lines(x+47,yy+24,wrap(names.get(item,item),146,15.8,True),15.8,True,INK,18)
    s.rect(28,705,844,45,SURFACE);s.text(44,735,'Integrate the decisions in one versioned record for each component and intended act.',17.4,True)
    return s
def ecosystem():
    s=Scene('Figure-G1',900,780,'Where the SoK contributes to IGHE','Four strands of the IGHE publication catalogue connect to historical interpretation, rights stewardship and tests of educational transfer.')
    header(s,'IGHE CONTRIBUTION MAP','How this SoK builds on IGHE’s published work','The arrows show how a published idea informs an analytical decision in this report.')
    items=[
        ('2017 liberal arts report','Interdisciplinary curricula and global perspectives','RQ1 · Trace changes in the conditions for reuse.','Compare whose knowledge can travel.',BLUE),
        ('Working group on educational innovation','Context, durable skills and teaching capability','RQ2 · Assign responsibilities across disciplines.','Record who can adapt and maintain a lesson.',DARK_TEAL),
        ('Lab Sharing and student perspectives','Tanci, interpretation and participation in dialogue','RQ2 · Review a translation with local contributors.','Record choices about voice, permission and context.',PURPLE),
        ('Six pedagogical research reports','Pace, feedback, assessment and learning design','RQ3 · Specify what a new class could demonstrate.','Link a local evaluation to a documented decision.',BLUE)]
    for i,(a,b,c,d,col) in enumerate(items):
        y=148+i*143;s.rect(28,y,844,121,LIGHT if i%2==0 else WHITE);s.rect(28,y,4,121,col)
        miniature(s,['world-map','clipboard','artist-palette','microscope'][i],41,y+27,49,col)
        s.lines(102,y+35,wrap(a,297,19,True),19,True,col,21);s.lines(102,y+80,wrap(b,297,16.3),16.3,False,MUTE,19)
        s.line([(406,y+56),(445,y+56)],col,2,arrow=True)
        s.lines(465,y+31,wrap(c,383,19,True),19,True,INK,22);s.lines(465,y+81,wrap(d,380,17),17,False,MUTE,20)
    s.text(29,753,'A connection identifies a design rationale. Its educational effects require an evaluation.',17.4,False,MUTE)
    return s
def labmap():
    s=Scene('Figure-G2',900,808,'Six lab reports and their proposed observations','A contribution map of six IGHE pedagogical research reports. Two publisher DOI labels conflict with Crossref title records.')
    header(s,'IGHE CONTRIBUTION MAP','What each lab report contributes to a future test','Each line links an IGHE research topic to an observation that the OER research agenda could collect.')
    rows=[('Intensive programmes','Teaching pace','Time and delayed unaided performance','.001'),('Feedback literacy','Revision authority','Which corrections enter the next release','.002'),('Assessment literacy','Shared criteria','Agreement on criteria and justification','.003'),('Asynchronous education','Access beyond class','Successful offline use and access barriers','.004'),('Metacognition','Reasoning after assistance','Explanation of an unfamiliar chart repair','See note'),('Authentic assessment','Transfer to a realistic task','A defensible chart from unfamiliar data','See note')]
    cols=[34,256,479,865]
    for x,t in zip(cols,['IGHE report','Decision in the SoK','Proposed observation','DOI*']):s.text(x,170,t,18,True,anchor='end' if x==865 else 'start')
    for i,(n,d,o,doi) in enumerate(rows):
        y=190+i*77;s.rect(27,y,846,72,LIGHT if i%2==0 else WHITE);s.line([(27,y+72),(873,y+72)],RULE,.8)
        for a,x,w,b,col in [(n,34,203,True,INK),(d,257,195,False,DARK_TEAL),(o,479,297,False,INK)]:
            s.lines(x,y+31,wrap(a,w,18,b),18,b,col,22)
        s.text(864,y+41,doi,16.6,True,PURPLE,'end')
    s.text(29,686,'* Prefix for the four matching records is 10.67039/ighe.gwr.',17.4,True)
    s.lines(29,724,['IGHE lists .005 for metacognition and .006 for authentic assessment. Crossref registers','the titles in reverse. Use the verified title pages for these two reports.'],17.1,False,MUTE,24)
    return s
