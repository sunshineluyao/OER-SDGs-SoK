"""Generate the reader and maintainer's two-page Space guide using the report's PDF dependency."""
import argparse
from pathlib import Path
import fitz
BASE='https://github.com/sunshineluyao/OER-SDGs-SoK'
SPACE='https://huggingface.co/spaces/zlysunshine/oer-sdgs-sok'
ROOT=Path(__file__).resolve().parents[1]
def build(path):
    doc=fitz.open();navy=(.063,.145,.22);teal=(.0,.38,.37);muted=(.25,.33,.38)
    def page(title,sub,steps,link_rows,num):
        pg=doc.new_page(width=595,height=842); pg.draw_rect(fitz.Rect(0,0,595,146),fill=navy,color=None)
        pg.insert_text((42,40),'OER ATLAS  /  OPEN SCIENCE',fontname='hebo',fontsize=10,color=(.5,.89,.82))
        pg.insert_text((42,82),title,fontname='hebo',fontsize=27,color=(1,1,1))
        pg.insert_text((42,114),sub,fontsize=11,color=(.86,.94,.95))
        y=184
        for i,(label,body) in enumerate(steps,1):
            pg.insert_text((43,y),str(i).zfill(2),fontname='hebo',fontsize=13,color=teal)
            pg.insert_text((81,y),label,fontname='hebo',fontsize=15,color=navy)
            box=fitz.Rect(81,y+11,549,y+80)
            assert pg.insert_textbox(box,body,fontsize=11.15,lineheight=1.32,color=muted)>=0
            y+=99
        for label,href in link_rows:
            rect=fitz.Rect(81,y-12,535,y+4);pg.insert_text((81,y),label,fontname='hebo',fontsize=10.5,color=teal);pg.insert_link({'kind':fitz.LINK_URI,'from':rect,'uri':href});y+=21
        pg.draw_line((42,785),(550,785),color=(.78,.84,.85));pg.insert_text((42,810),'Institute for Global Higher Education  |  Luyao Zhang',fontsize=9,color=muted);pg.insert_text((535,810),str(num),fontsize=10,color=muted)
    page('Explore a lesson across borders','A reader guide to the live research companion.',[
      ('Read the graphical abstract.','Start with the teacher translating a lesson. Choose History, Permissions and Learning to see how each research question leads to a method, finding and next decision. Open the full figure for the original vector diagram.'),
      ('Find a teaching practice.','Open World map. Select Datasets and databases and Asia. Choose ScienceDB to see its location, documented practice and sources. Use the named place buttons for the same evidence as the pins.'),
      ('Compare media and places.','Select Software and notebooks to find NeurIPS among international venues. Use the Rights explorer to compare what changes with the material, discipline or legal setting. The map locates examples and does not rank countries.'),
      ('Watch or read the five scenes.','In Research film, start the 30-second narrated animation or jump to a chapter. English captions and a transcript are available. Reduced-motion settings pause the automatic rotation in the explorer.')], [('Open the public OER Atlas',SPACE),('Open the research repository',BASE)],1)
    page('Update or reproduce the Space','One public source folder drives future deployments.',[
      ('Update the existing Space.','Edit the files in space/ on GitHub and merge them into main. The sync workflow publishes them to the existing Space. Check the workflow result, then verify the changed feature in the live app.'),
      ('Restore an interrupted upload.','The workflow uses the repository secret HF_TOKEN_OER. If the Hub denies the upload, check write access for this specific Space. After a token replacement, rerun the failed GitHub job.'),
      ('Run a copy locally.','Unzip the Space package. In the folder containing index.html and README.md, run python -m http.server 8000 and visit http://localhost:8000. The local outline and examples also work when street tiles are unavailable.'),
      ('Create an independent public copy.','On Hugging Face choose Create Space, select the Static SDK and an available name. Upload the contents of the unzipped folder to the root, including all subfolders and README.md. Open the App tab and verify the map and film.')], [('Read the complete upload and troubleshooting guide',BASE+'/blob/main/docs/SPACE-UPLOAD.md'),('Open deployment history',BASE+'/actions/workflows/sync-space.yml'),('Check credits and component licenses',SPACE+'/blob/main/CREDITS.md')],2)
    doc.set_metadata({'title':'OER Atlas | Reader and maintainer guide','author':'Luyao Zhang'});path.parent.mkdir(parents=True,exist_ok=True);doc.save(path,deflate=True,no_new_id=True)
if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--out',type=Path,default=ROOT/'build/IGHE-OER-Space-Upload-Guide.pdf');build(ap.parse_args().out)
