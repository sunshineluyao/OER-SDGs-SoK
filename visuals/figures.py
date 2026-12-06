"""Layouts and data bindings for the report figures."""
from scene import *
from fluent import miniature
import csv
D=HERE/'data'
def read(name):
    with (D/name).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def fig1():
    s=Scene('Figure-1',900,917,'How the OER ecosystem developed','Four periods compare resources, permissions and practice. The lower panel identifies learners, educators, repositories and public institutions.')
    top(s,'How resources, permissions and practice developed','Selected milestones in the resources, permissions and practices that support reuse.')
    edges=[24,166,413,661,876]
    for x,lab,c in zip(edges[1:4],['Resources and tools','Permissions and policy','Practice and cooperation'],[BLUE,DARK_TEAL,PURPLE]):
        s.rect(x+3,133,29,4,c);s.text(x+3,168,lab,17.2,True)
    s.text(28,168,'Period',17.2,True)
    data=json.loads((D/'history-periods.json').read_text())
    ys=[181,286,404,507,620]
    for i,(period,*cells) in enumerate(data):
        y=ys[i];h=ys[i+1]-y
        if i%2==0:s.rect(24,y,852,h,LIGHT)
        s.line([(24,y),(876,y)],RULE,1)
        s.text(28,y+35,period,19,True,BLUE)
        for j,lines in enumerate(cells):
            if lines:s.lines(edges[j+1]+4,y+32,lines,17.3,step=22)
            else:s.text(edges[j+1]+4,y+32,'—',18,False,MUTE)
    s.line([(24,620),(876,620)],RULE,1)
    s.text(28,649,'A dash marks a period without a selected example in that strand.',16,False,MUTE)
    s.text(25,702,'Who makes reuse possible?',25,True)
    info=json.loads((D/'history-roles.json').read_text())
    for i,(icon,one,two,desc,col) in enumerate(info):
        x=24+288*i
        if i:s.line([(x-9,724),(x-9,892)],RULE,1)
        s.icon(icon,x+4,723,74,col);s.lines(x+5,819,[one,two],19,True,step=23)
        s.lines(x+5,866,desc,16.4,col=MUTE,step=21)
    return s
def fig2():
    s=Scene('Figure-2',900,890,'From a public data file to a teaching plot','A source table and three reproducible transformations lead to a line chart with all twelve observations for each country on one common scale.')
    top(s,'One data file, two country series','Software Carpentry’s Oceania exercise uses one source table for both country series.')
    s.rect(24,130,426,242,LIGHT);s.line([(24,130),(450,130)],BLUE,3)
    s.rect(465,130,411,242,BG);s.line([(465,130),(876,130)],DARK_TEAL,3)
    s.text(39,166,'A   Source CSV',23,True);s.text(479,166,'B   Transform in Python',23,True)
    s.icon('file-text',391,138,47,BLUE);s.icon('computer',817,137,48,TEAL)
    for x,a in [(38,'Country'),(320,'1952'),(431,'2007')]:s.text(x,209,a,17,True,anchor='start' if x==38 else 'end')
    s.line([(39,222),(432,222)],RULE)
    rows=read('gapminder_gdp_oceania.csv'); yrs=[int(k.rsplit('_',1)[1]) for k in rows[0] if k!='country']
    for i,r in enumerate(rows):
        y=260+i*42;s.text(39,y,r['country'],18,True)
        for x,yr in [(320,yrs[0]),(431,yrs[-1])]:s.text(x,y,f"{float(r['gdpPercap_'+str(yr)]):,.1f}",18,anchor='end')
    s.text(39,347,'First and last years, rounded.',16.5,False,MUTE)
    for i,txt in enumerate(['Read the CSV by country.','Extract years from column names.','Plot each country on a common scale.']):
        y=214+52*i;s.oval(493,y-5,12,SURFACE);s.text(493,y+1,str(i+1),15,True,DARK_TEAL,'middle');s.text(515,y,txt,17.5)
    s.text(25,426,'C   Compare the two series',25,True)
    s.icon('chart',812,388,52,BLUE)
    s.text(26,463,'GDP per capita in the source data',18,False,MUTE)
    left,top_,right,bottom=112,491,665,802
    px=lambda y:left+(y-1952)/55*(right-left)
    py=lambda v:bottom-v/40000*(bottom-top_)
    for k in [0,10000,20000,30000,40000]:
        y=py(k);s.line([(left,y),(right,y)],RULE,1);s.text(left-13,y+6,f'{k:,}',16.5,False,MUTE,'end')
    for yr in [1952,1962,1972,1982,1992,2002,2007]:
        x=px(yr);s.line([(x,bottom),(x,bottom+6)],MUTE);s.text(x,bottom+29,str(yr),16,False,MUTE,'middle')
    for i,r in enumerate(rows):
        col=BLUE if i==0 else DARK_TEAL;pts=[(px(y),py(float(r[f'gdpPercap_{y}']))) for y in yrs]
        s.line(pts,col,3.8,None if i==0 else [9,5],key=r['country'])
        for x,y in pts:
            if i:s.rect(x-3.6,y-3.6,7.2,7.2,WHITE,col,2)
            else:s.oval(x,y,4.1,WHITE,col,2)
        last=pts[-1][1];s.line([(right+6,last),(right+19,last)],col,2.2);s.text(right+25,last+7,r['country'],19,True,col)
    s.text((left+right)/2,867,'Year',18,True,anchor='middle')
    return s
def fig3():
    s=Scene('Figure-3',900,964,'Handoffs across the OER production life cycle','An eight-stage chain links activities, handoffs and people. Review at stage five and adaptation at stage seven each feed back into lesson design at stage three.')
    top(s,'Who is responsible at each handoff?','Each stage identifies an output that another person can inspect or carry forward.')
    s.icon('folder',814,23,65,TEAL)
    s.rect(24,131,852,51,SURFACE)
    for x,t in [(96,'Stage'),(366,'Handoff'),(636,'People responsible')]:s.text(x,164,t,20,True)
    rows=read('life_cycle_stages.csv')
    for i,r in enumerate(rows):
        y=186+i*78;cy=y+38
        if i%2==1:s.rect(84,y,792,77,LIGHT)
        s.line([(87,y+76),(876,y+76)],RULE,.9)
        if i<7:s.line([(63,cy+15),(63,cy+62)],BLUE,2.3,arrow=True,key='Next stage')
        s.oval(63,cy,14,BLUE if i==2 else SURFACE,BLUE,2);s.text(63,cy+6,r['stage'],17,True,WHITE if i==2 else INK,'middle')
        miniature(s,['bullseye','key','artist-palette','package','magnifying-glass-tilted-left','file-cabinet','open-book','hammer-and-wrench'][i],94,cy-21,42,[BLUE,DARK_TEAL,PURPLE][i%3])
        for j,(k,x,lim) in enumerate([('activity',148,200),('handoff',366,245),('responsible_people',636,235)]):
            b=j==0;ls=wrap(r[k],lim,18,b);s.lines(x,cy+6-(len(ls)-1)*11,ls,18,b,INK,22)
    stage=lambda n:224+(n-1)*78
    for idx,via,offset in [(5,23,-5),(7,11,5)]:
        y=stage(idx);target=stage(3)+offset
        s.line([(48,y),(via,y),(via,target),(46,target)],DARK_TEAL,2,[6,4],arrow=True,key=f'Feedback {idx} to 3')
    s.line([(27,864),(86,864)],BLUE,2.8,arrow=True);s.text(98,870,'Next stage',18,True)
    s.line([(270,864),(329,864)],DARK_TEAL,2.8,[6,4],arrow=True);s.text(341,870,'Feedback to lesson design',18,True)
    s.rect(24,904,852,43,LIGHT);s.text(36,932,'Table 3 gives format-specific checks for production and review.',17,False,MUTE)
    return s
def fig4():
    s=Scene('Figure-4',900,967,'Where is the evidence for multimedia OER?','The four columns show coding for six direct OER studies and twelve adjacent studies. Each filled cell names the kind of contribution. A dash represents an unassigned role.')
    top(s,'Where is the evidence for multimedia OER?','The four domains distinguish direct OER evidence from results in adjacent fields.')
    for j,(k,lbl,col) in enumerate([('E','Human study',BLUE),('S','Research synthesis',DARK_TEAL),('T','Technical evaluation',PURPLE),('C','Conceptual work',INK)]):
        x=[24,219,462,710][j];s.rect(x,126,24,24,blend(col,WHITE,.90));s.text(x+12,144,k,16,True,col,'middle');s.text(x+31,144,lbl,16.3,False,INK)
    s.rect(24,166,852,55,SURFACE)
    s.text(35,199,'Source',18,True);cx=[413,542,663,803]
    for x,ls in zip(cx,[['Learning','outcomes'],['Task','performance'],['Human','agency'],['Reuse across','contexts']]):s.lines(x,188,ls,16.5,True,step=19,anchor='middle')
    rows=read('evidence_use_matrix.csv'); refs=json.loads((D/'figure4-citations.json').read_text())
    cols={'E':BLUE,'S':DARK_TEAL,'T':PURPLE,'C':INK}
    y=226
    for i,r in enumerate(rows):
        if i in (0,6):
            col=BLUE if i==0 else DARK_TEAL;s.rect(24,y,852,30,WHITE);s.rect(24,y+5,4,19,col);s.text(36,y+21,'Direct OER research  ·  6 works' if i==0 else 'Adjacent research  ·  12 works',17,True,col);y+=34
        if i%2==0:s.rect(24,y,852,31,LIGHT)
        s.text(36,y+21.5,r['label']+' ['+str(refs[r['source_key']])+']',16.5)
        for x,k in zip(cx,['learning','task_performance','agency','boundary_work']):
            v=r[k]
            if v:
                co=cols[v];s.rect(x-13,y+3,26,24,blend(co,WHITE,.87));s.text(x,y+21.2,v,16.5,True,co,'middle')
            else:s.text(x,y+20.5,'—',16,False,MUTE,'middle')
        y+=32
    s.line([(24,y+3),(876,y+3)],RULE)
    s.text(25,y+34,'A dash marks a domain to which the report did not assign the source.',16.3,False,MUTE)
    s.rect(24,y+54,4,39,CORAL);s.lines(38,y+68,['Three direct OER syntheses address learning outcomes.','All sources coded for task performance come from adjacent research.'],17.2,True,INK,22)
    return s
def fig5():
    s=Scene('Figure-5',900,795,'Research priorities for sustainable OER reuse','A prospective agenda connects six open questions to three study areas. The first and third areas relate to SDGs 4 and 17 respectively.')
    top(s,'What should future studies test?','Six open questions guide three proposed lines of inquiry.')
    items=json.loads((D/'research-agenda.json').read_text())
    for i,(ic,col,title,rel,q,what,pair) in enumerate(items):
        y=126+i*216;s.rect(24,y,852,198,BG if i!=1 else LIGHT);s.rect(24,y,4,198,col)
        s.icon(ic,40,y+36,118,col);s.text(178,y+36,title,24,True);s.text(178,y+64,rel,17.5,True,DARK_TEAL if col==TEAL else col)
        s.text(178,y+101,q,21,True);s.text(178,y+133,what,18,False,MUTE)
        s.line([(178,y+151),(844,y+151)],RULE,1);s.text(178,y+176,pair,17,True)
    return s
from rights_figures import hero,taxonomy,ecosystem,labmap
def figures():return [hero(),fig1(),fig2(),taxonomy(),fig3(),fig4(),fig5(),ecosystem(),labmap()]
