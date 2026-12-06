"""Derive the period register, stage-by-case matrix and evidence counts using only Python 3."""
from pathlib import Path
import argparse,csv,collections
def read(path):
    with path.open(encoding='utf-8-sig',newline='') as stream:return list(csv.DictReader(stream))
def write(path,names,rows):
    with path.open('w',encoding='utf-8',newline='') as stream:
        f=csv.DictWriter(stream,fieldnames=names);f.writeheader();f.writerows(rows)
def main():
    p=argparse.ArgumentParser();p.add_argument('--data',type=Path,default=Path(__file__).resolve().parents[1]/'data');p.add_argument('--out',type=Path,default=Path(__file__).resolve().parent);opt=p.parse_args();opt.out.mkdir(parents=True,exist_ok=True)
    events=read(opt.data/'milestone_register.csv')
    events.append(dict(year='2017',event='Published study of situated open educational practices',strand='Practice and cooperation',source_key='CR17',url='https://doi.org/10.19173/irrodl.v18i5.3096'))
    for ev in events:
        y=int(ev['year'])
        ev['period']=next(f'{start}–{end}' for start,end in [(1999,2006),(2007,2013),(2014,2019),(2020,2025)] if start<=y<=end)
        ev['record_type']='scholarly study' if ev['source_key']=='CR17' else 'institutional milestone'
    write(opt.out/'rq1_period_register.csv',['period','year','strand','event','record_type','source_key','url'],sorted(events,key=lambda x:int(x['year'])))
    cases=read(opt.data/'public_case_register.csv');stages=read(opt.data/'life_cycle_stages.csv');basis=read(Path(__file__).with_name('rq2_model_basis.csv'))
    rows=[]
    for s,g in zip(stages,basis):
        num=int(s['stage']);subset=[c for c in cases if num in [int(x) for x in c['relevant_stages'].split(',')]]
        rows.append(dict(stage=num,proposed_activity=s['activity'],model_locator=g['model_locator'],prior_operation=g['prior_operation'],synthesis_decision=g['synthesis_decision'],documentary_records=len(subset),source_keys=' | '.join(c['source_key'] for c in subset),observable_handoff=s['handoff']))
    write(opt.out/'rq2_stage_evidence.csv',list(rows[0]),rows)
    formats=list(dict.fromkeys(c['format'] for c in cases))
    rows=[]
    for f in formats:
        vals=[c for c in cases if c['format']==f];r={'format':f,'records':len(vals)}
        for s in stages:r['stage_'+s['stage']]=' | '.join(c['source_key'] for c in vals if s['stage'] in [a.strip() for a in c['relevant_stages'].split(',')])
        rows.append(r)
    write(opt.out/'rq2_format_stage_matrix.csv',list(rows[0]),rows)
    works=read(opt.data/'evidence_use_matrix.csv');rows=[]
    for rel,name in [('D','Direct OER'),('A','Adjacent')]:
        for domain in ['learning','task_performance','agency','boundary_work']:
            selected=[r for r in works if r['relation']==rel and r[domain]]
            codes=collections.Counter(s[domain] for s in selected)
            row=dict(relationship=name,domain=domain,assigned_sources=len(selected),empirical_human=codes['E'],research_synthesis=codes['S'],technical_evaluation=codes['T'],conceptual=codes['C'],source_keys=' | '.join(a['source_key'] for a in selected));rows.append(row)
    write(opt.out/'rq3_domain_counts.csv',list(rows[0]),rows)
if __name__=='__main__':main()
