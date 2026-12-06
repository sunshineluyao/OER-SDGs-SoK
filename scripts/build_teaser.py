"""Regenerate the GitHub overview as editable SVG and diagrams.net geometry."""
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"visuals"))
from scene import Scene
def main():
    teal="#68E5D4";violet="#B49AFF";gold="#FFD089";bright="#F6FAFF";muted="#BAD0DA";panel="#152b40"
    s=Scene("reproduction-pipeline",1150,650,"Reproducing the OER report","Sources and registered observations feed three analyses, then the paper, editable graphics and public demo.")
    s.rect(0,0,1150,650,"#0B1B2D")
    for x in range(28,1130,48):
        for y in range(19,640,48):s.oval(x,y,1,"#214052")
    s.text(40,50,"IGHE     /     OPEN EDUCATION RESEARCH",16,True,teal)
    s.text(40,115,"How the report can be reproduced",48,True,bright)
    s.text(42,151,"Trace a result from its source record to the published table, graphic or interactive view.",22,False,muted)
    for x,label,color in [(40,"PUBLIC RECORDS",teal),(430,"RESEARCH QUESTIONS",violet),(821,"PUBLIC OUTPUTS",gold)]:s.text(x,225,label,16,True,color)
    for y,title,sub in [(248,"1   Find the sources","Query links and frozen observations"),(344,"2   Inspect the evidence","Dates, cases, source terms and DOIs"),(440,"3   Check the inputs","Hashes and per-component credits")]:
        s.rect(40,y,300,78,panel,"#387575",1.5,8);s.text(58,y+30,title,21,True,bright);s.text(58,y+56,sub,16,False,muted)
    s.rect(420,248,309,270,"#1B2944","#8977C5",2,12)
    for i,(num,title,sub) in enumerate([("01","OER ecosystem history","Four periods"),("02","Multimedia lifecycle","Eight handoffs · three axes"),("03","Open questions","18 works · six proposed tests")]):
        y=289+79*i;s.oval(455,y,13,"#283B59",violet,1.5);s.text(455,y+4,num,12,True,violet,"middle");s.text(479,y,title,21,True,bright);s.text(479,y+23,sub,16,False,muted)
        if i!=2:s.line([(444,y+42),(704,y+42)],"#405071",1)
    for i,(title,sub) in enumerate([("Publication","Word, PDF and source registers"),("Vector graphics","9 figures · 15 tables · draw.io"),("Public demonstration","Interactive 3D atlas · 30 s film")]):
        y=248+i*96;s.rect(811,y,298,78,panel,"#817455",1.5,8);s.text(831,y+32,title,21,True,bright);s.text(831,y+56,sub,16,False,muted)
    for y in (287,383,479):
        s.line([(340,y),(367,y),(367,383)],teal,1.5)
        s.line([(782,383),(782,y),(810,y)],gold,1.5,arrow=True)
    s.line([(367,383),(420,383)],teal,2,arrow=True);s.line([(730,383),(782,383)],gold,2)
    s.line([(40,562),(1109,562)],"#3A5468",1)
    for x,first,second,col in [(40,"12","media types",teal),(370,"4","disciplinary settings",violet),(757,"4","legal settings",gold)]:
        s.text(x,609,first,34,True,col);s.text(x+54,607,second,20,False,bright)
    s.export(ROOT/"docs")
if __name__=="__main__":main()
