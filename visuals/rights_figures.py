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
    s=Scene('Graphical-abstract',900,1220,'Where is open education headed?',
            'Three subquestions answer a common question by tracing the history of sharing, comparing the work of adapting a lesson and identifying the evidence still needed. The intellectual merits panel links research on innovation, educational resources and learning. The practical impacts panel identifies actions for scholars, policy teams and teachers.')
    header(s,'GRAPHICAL ABSTRACT','Where is open education headed?',
           'Open educational resources (OER) can be shared and adapted across disciplines and borders.')
    s.rect(27,122,846,77,SURFACE);s.icon('notebook',38,128,62,BLUE)
    s.text(120,148,'Why now?',21,True,BLUE)
    s.lines(120,171,['With generative artificial intelligence (AI), teams can draft a version before a community',
                     'checks its rights, chooses what to adapt or tests what students can do on their own.'],17.5,step=20)
    s.text(28,216,'Guiding question',15.7,True,BLUE)
    s.lines(28,237,['How can communities draw on the history of open education to share, adapt and',
                    'sustain resources that support learning across disciplines and countries in the',
                    'age of generative AI?'],18.6,True,step=19)
    s.line([(28,284),(872,284)],RULE)
    s.text(39,312,'Three subquestions',17.5,True)
    s.text(270,312,'Method and discipline',17.5,True)
    s.text(614,312,'Finding',17.5,True)
    rows=[
        (BLUE,'books',['How did the OER','ecosystem evolve?'],'Qualitative historical analysis',
         ['Compare four periods. Check what each','policy or dated release documents.'],
         ['Management and organizational history'],['[184, 185]'],
         ['Universities published course','materials. Later policy linked','OER with publications, software','and data. One lesson can draw','on all three.']),
        (DARK_TEAL,'key',['How do teams make,','adapt and sustain','multimedia OER?'],'Qualitative comparative analysis',
         ['Check a model against 16 records.','Classify the materials. Ask what each','legal system allows people to do.'],
         ['Health evidence synthesis, information','systems and comparative law'],['[186, 187, 188]'],
         ['Eight stages span design to','upkeep. The reuse guide covers','12 media types, four fields','and four legal settings.','Software checks files. People','judge meaning and consent.']),
        (PURPLE,'magnifying-glass-tilted-left',['What remains open','about learning, shared','decisions and upkeep?'],'Qualitative coding and quantitative counts',
         ['Group 18 works by topic and relevance.','Count the works in each group to see','where the sample contains evidence.'],
         ['Clinical epidemiology and policy evaluation'],['[189, 190, 191]'],
         ['Six proposed studies ask','about reuse, learning, who','decides, whose views count,','total costs and how people','judge quality.'])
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
        s.lines(614,y+34,finding,16.3,step=18.3 if len(finding)>5 else 20.5)
        if i<2:s.line([(602,y+133),(602,y+145)],col,1.7,arrow=True)
    s.line([(28,769),(872,769)],RULE)
    def source(x,y,author,number,doi,role='method'):
        label=author+' ['+str(number)+']';url='https://doi.org/'+doi
        s.text(x,y,label,15,False,BLUE)
        text_node=s.svg[-1];s.svg.remove(text_node)
        hyperlink=el(s.svg,'a',href=url,**{'{http://www.w3.org/1999/xlink}href':url,f'data-{role}-ref':str(number)})
        hyperlink.append(text_node)
        cell=s.root[-1];s.root.remove(cell)
        obj=el(s.root,'object',id=cell.attrib.pop('id'),label=cell.attrib.pop('value'),link=url)
        obj.append(cell)
    s.text(28,794,'Intellectual merits',22.5,True)
    s.lines(28,816,['Following the same lesson across communities helps explain why access, local control over',
                    'teaching and lasting student learning may develop at different rates.'],16.8,step=19)
    s.text(28,858,'From innovation to the classroom',16.2,True,BLUE)
    s.text(458,858,'From permission to participation',16.2,True,DARK_TEAL)
    s.lines(28,878,['Organizational history and innovation economics',
                    'explain changes in production. Computer science and',
                    'information science trace the version a class received.'],15.1,step=17.2)
    s.lines(458,878,['Comparative law and public governance distinguish',
                     'who may revise a lesson from whose ideas reach class.',
                     'Education research asks what students learn from it.'],15.1,step=17.2)
    source(28,934,'Aghion and Howitt (1992)',7,'10.2307/2951599','literature')
    source(316,934,'Camilleri et al. (2014)',12,'10.2791/80171','literature')
    source(610,934,'Tlili et al. (2025)',19,'10.1057/s41599-025-04644-y','literature')
    s.rect(28,943,844,35,SURFACE)
    s.text(38,965,'Future research',15.5,True,BLUE)
    s.lines(180,957,['Compare two adaptations, trace decisions and costs, then ask students to solve an',
                     'unfamiliar problem without help several weeks later.'],14.7,step=16)
    s.text(28,999,'Practical impacts',18.4,True)
    for i,(label,action,icon,col) in enumerate([
        ('Scholars','Compare versions','microscope',BLUE),
        ('Policy teams','Trace decisions and costs','classical-building',DARK_TEAL),
        ('Teaching teams','Assess independent work','graduation-cap',PURPLE)]):
        x=28+i*284;s.rect(x,1005,263,2,col);miniature(s,icon,x,1008,34,col)
        s.text(x+41,1021,label,15.5,True,col);s.text(x+41,1038,action,14.7)
    s.line([(28,1048),(872,1048)],RULE)
    s.text(28,1068,'Recent sources for each method',18.7,True)
    citations=[
        ('RQ1 · Select periods','Academy of Management Review','Sadeghi et al. (2025)',184,'10.5465/amr.2022.0396',BLUE),
        ('RQ1 · Read records','Organization Studies','Heller (2023)',185,'10.1177/01708406231156978',BLUE),
        ('RQ2 · Test a model','BMJ Evidence-Based Medicine','Booth et al. (2024)',186,'10.1136/bmjebm-2023-112620',DARK_TEAL),
        ('RQ2 · Classify items','Electronic Markets (worked example)','Bartels et al. (2025)',187,'10.1007/s12525-025-00841-4',DARK_TEAL),
        ('RQ2 · Compare laws','The Cambridge Handbook of Comparative Law','Husa (2024)',188,'10.1017/9781108914741.004',DARK_TEAL),
        ('RQ3 · Map the studies','Research Synthesis Methods','Khalil et al. (2025)',189,'10.1017/rsm.2025.25',PURPLE),
        ('RQ3 · Interpret counts','BMJ Evidence-Based Medicine','Campbell et al. (2025)',190,'10.1136/bmjebm-2023-112389',PURPLE),
        ('RQ3 · Date updates','Journal of Clinical Epidemiology','Kozakiewicz et al. (2026)',191,'10.1016/j.jclinepi.2026.112211',PURPLE)]
    for i,(purpose,venue,author,number,doi,col) in enumerate(citations):
        x=28+(i%2)*430;y=1093+(i//2)*34
        s.text(x,y,purpose,14.9,True,col);source(x+174,y,author,number,doi)
        s.text(x,y+16,venue,14.5,False,INK)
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
