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
    s=Scene('Graphical-abstract',900,990,'Where is open education headed?','The review connects OER ecosystem evolution, the multimedia lifecycle, and an agenda for research on learning, governance and sustainability.')
    header(s,'GRAPHICAL ABSTRACT','Where is open education headed?','Open educational resources (OER) can be shared and adapted across disciplines and borders.')
    s.rect(27,132,846,108,SURFACE);s.icon('notebook',39,144,72,BLUE)
    s.text(129,168,'Why now?',23,True,BLUE)
    s.lines(129,195,['AI can remake a lesson before a partner confirms permissions,','tests learning or agrees to maintain the next edition.'],19,step=24)
    s.text(28,281,'How has the OER ecosystem evolved, and what comes next',27,True)
    s.text(28,315,'for open education across disciplines and borders in the era of generative AI?',23,True)
    s.line([(28,345),(871,345)],RULE)
    s.text(41,378,'Research question',19,True);s.text(321,378,'Method',19,True);s.text(551,378,'Finding and next decision',19,True)
    cols=[BLUE,DARK_TEAL,PURPLE]
    items=[(['How did the OER','ecosystem evolve?'],['Four historical periods','Institutional records'],['Shared courseware grew to include','code and data as communities and','institutions developed new practices.']),
      (['How are multimedia','OER made and','maintained?'],['Framework synthesis','Rights comparison'],['Eight stages from design to upkeep.','12 media types, 4 fields, 4 legal settings.','Tools check files. People review rights.']),
      (['Which questions','remain open for the','future of education?'],['Evidence-and-gap map','18 selected works'],['Six priorities cover reuse, learning,','authority, culture, costs and','credible signs of quality.'])]
    for i,((a,b,c),col) in enumerate(zip(items,cols)):
        y=399+i*110;s.rect(28,y,844,98,LIGHT if i%2==0 else WHITE);s.rect(28,y,5,98,col)
        miniature(s,['books','key','magnifying-glass-tilted-left'][i],42,y+24,53,col)
        s.text(108,y+22,'RQ'+str(i+1),15.5,True,col);s.lines(108,y+49,a,17.4,True,step=21);s.lines(321,y+42,b,17.4,step=22);s.lines(551,y+30,c,17.5,step=22)
        if i<2:s.line([(541,y+90),(541,y+107)],col,2,arrow=True)
    s.line([(28,735),(872,735)],RULE)
    s.text(29,774,'Intellectual contribution',23,True)
    s.lines(29,804,['Connect ecosystem change and multimedia production to questions about learning,','whose knowledge counts, and who sustains open education.'],18.8,step=23)
    s.text(29,875,'Practical uses',23,True)
    for i,(lab,val,col) in enumerate([('Scholars','Design comparative studies',BLUE),('Policy teams','Set partnership criteria',DARK_TEAL),('Practitioners','Hand over a usable lesson',PURPLE)]):
        x=29+i*285;s.rect(x,893,265,3,col);miniature(s,['microscope','classical-building','graduation-cap'][i],x,910,51,col);s.text(x+59,924,lab,18,True,col);s.lines(x+59,948,wrap(val,200,16.8),16.8,step=19)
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
