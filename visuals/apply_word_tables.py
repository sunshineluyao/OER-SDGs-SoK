"""Apply the edition's native table styling to an existing copy of this publication."""
from pathlib import Path
import argparse
from zipfile import ZipFile, ZIP_DEFLATED
from lxml import etree as ET
from word_tables import edit_tables,q
from tables import table_data
def main():
    p=argparse.ArgumentParser();p.add_argument('input',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
    if a.input.resolve()==a.output.resolve():p.error('Choose a different output file.')
    with ZipFile(a.input) as src:
        doc=ET.fromstring(src.read('word/document.xml'))
        tb=doc.findall('.//'+q('body')+'/'+q('tbl'));models=table_data()
        dimensions=[[len(t.findall(q('tr'))),len(t.find(q('tr')).findall(q('tc')))] for t in tb]
        expected=[[len(t['rows']),len(t['rows'][0])] for t in models]
        if dimensions!=expected:p.error('The input table structure differs from this publication.')
        edit_tables(doc)
        with ZipFile(a.output,'w',ZIP_DEFLATED) as out:
            for name in src.namelist():
                data=ET.tostring(doc,encoding='UTF-8',xml_declaration=True,standalone=True) if name=='word/document.xml' else src.read(name)
                out.writestr(name,data)
if __name__=='__main__':main()
