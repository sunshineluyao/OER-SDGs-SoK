"""Rebuild editable vector artwork and print exports using local, open-source tools."""
import argparse,os,shutil,subprocess
from scene import HERE,Path,write_drawio
def main():
    p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=Path('build'));p.add_argument('--only',choices=['figures','tables','all'],default='all');p.add_argument('--pdf',action='store_true');a=p.parse_args()
    export_env={**os.environ,"SOURCE_DATE_EPOCH":"1796515200","TZ":"UTC"}
    groups={}
    if a.only in ['all','figures']:
        from figures import figures
        groups['figures']=figures()
    if a.only in ['all','tables']:
        from tables import tables
        groups['tables']=tables()
    for kind,scenes in groups.items():
        directory=a.output/kind;directory.mkdir(parents=True,exist_ok=True)
        for s in scenes:
            s.export(directory)
            if a.pdf:
                subprocess.run(['inkscape',str(directory/(s.name+'.svg')),'--export-area-page','--export-type=pdf','--export-filename='+str(directory/(s.name+'.pdf'))],check=True,env=export_env)
        write_drawio(scenes,a.output/('IGHE-OER-'+kind.title()+'.drawio'))
    if a.only=='all':write_drawio(groups['figures']+groups['tables'],a.output/'IGHE-OER-Visuals.drawio')
if __name__=='__main__':main()
