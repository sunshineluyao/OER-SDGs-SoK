"""Build the editable manuscript and print PDF with live citations and an attached companion."""
import json, os, re, subprocess, tempfile
from copy import deepcopy
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
from lxml import etree as E
import fitz
ROOT=Path(__file__).resolve().parents[1];STEM="IGHE-OER-Ecosystem-Publication";COMP="IGHE-OER-Companion.zip"
W="{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
def update_cell(cell,value):
    """Carry the native style into an amended cell and preserve clickable citations."""
    before=cell.find(W+"p")
    paragraph_style=before.find(W+"pPr") if before is not None else None
    run_style=next(iter(cell.iter(W+"rPr")),None)
    for para in cell.findall(W+"p"):cell.remove(para)
    def run(parent,text):
        node=E.SubElement(parent,W+"r")
        if run_style is not None:node.append(deepcopy(run_style))
        leaf=E.SubElement(node,W+"t");leaf.set("{http://www.w3.org/XML/1998/namespace}space","preserve");leaf.text=text
    for line in value.split("\n"):
        para=E.SubElement(cell,W+"p")
        if paragraph_style is not None:para.append(deepcopy(paragraph_style))
        for bit in re.split(r"(\[\d+(?:, \d+)*\])",line):
            if not bit:continue
            if not re.fullmatch(r"\[\d+(?:, \d+)*\]",bit):run(para,bit);continue
            run(para,"[")
            for i,n in enumerate(bit[1:-1].split(", ")):
                if i:run(para,", ")
                link=E.SubElement(para,W+"hyperlink");link.set(W+"anchor","ref_"+n);run(link,n)
            run(para,"]")

def add_graphical_abstract_links(pdf, figure_path):
    """Preserve the SVG literature and method citations when Writer exports the vector illustration."""
    sources = E.parse(str(figure_path)).xpath("//*[local-name()='a' and (@data-method-ref or @data-literature-ref)]")
    if not sources:
        return
    source_page = next(page for page in pdf if page.get_text().lstrip().startswith("Graphical abstract  "))
    existing = {link.get("uri") for link in source_page.get_links()}
    for source in sources:
        uri = source.get("href")
        if uri in existing:
            continue
        label = "".join(source.itertext()).strip()
        places = source_page.search_for(label)
        if len(places) != 1:
            raise ValueError(f"Cannot locate source citation in the graphical abstract: {label}")
        source_page.insert_link({"kind": fitz.LINK_URI, "from": places[0], "uri": uri})

def build(out,art):
    export_env={**os.environ,"SOURCE_DATE_EPOCH":"1796515200","TZ":"UTC"}
    manuscript=ROOT/"manuscript"
    parts={p.relative_to(manuscript).as_posix():p.read_bytes() for p in manuscript.rglob("*") if p.is_file()}
    document=E.fromstring(parts["word/document.xml"]);tables=document.findall(".//"+W+"body/"+W+"tbl")
    records=json.loads((ROOT/"visuals/data/tables.json").read_text())
    if len(tables)!=len(records):raise ValueError("Manuscript and table register differ in table count")
    for table,record in zip(tables,records):
        rows=table.findall(W+"tr")
        if len(rows)!=len(record["rows"]):raise ValueError("Review table geometry for "+record["id"])
        for row,values in zip(rows,record["rows"]):
            cells=row.findall(W+"tc")
            if len(cells)!=len(values):raise ValueError("Review column geometry for "+record["id"])
            for cell,v in zip(cells,values):
                text="".join(n.text or "" for n in cell.iter(W+"t"))
                # Preserve linked references and paragraph styles in the editorial XML.
                if re.sub(r"\s","",text)!=re.sub(r"\s","",v):
                    update_cell(cell,v)
    parts["word/document.xml"]=E.tostring(document,encoding="UTF-8",xml_declaration=True,standalone=True)
    with tempfile.TemporaryDirectory() as folder:
        temp=Path(folder)
        for svg in sorted((art/"figures").glob("*.svg")):
            slug=svg.stem;num=re.fullmatch(r"Figure-(\d)",slug)
            ids=("figure_"+num.group(1),"image"+num.group(1)) if num else (slug,slug)
            emf=temp/(slug+".emf")
            subprocess.run(["inkscape",str(svg),"--export-text-to-path","--export-type=emf","--export-filename="+str(emf)],stdout=subprocess.DEVNULL,stderr=subprocess.PIPE,check=True,env=export_env)
            parts["word/media/"+ids[0]+".svg"]=svg.read_bytes();parts["word/media/"+ids[1]+".emf"]=emf.read_bytes()
        word=out/(STEM+".docx")
        with ZipFile(word,"w",ZIP_DEFLATED,compresslevel=8) as z:
            for name,b in sorted(parts.items()):
                member=ZipInfo(name,(2026,12,6,0,0,0))
                member.compress_type=ZIP_DEFLATED
                member.external_attr=0o644<<16
                z.writestr(member,b,compresslevel=8)
        subprocess.run(["soffice","-env:UserInstallation="+(temp/"lo").as_uri(),"--headless","--convert-to","pdf","--outdir",str(temp),str(word)],check=True,stdout=subprocess.DEVNULL,env=export_env)
        with fitz.open(temp/(STEM+".pdf")) as pdf:
            found=0
            for page in pdf:
                for l in page.get_links():
                    if l.get("file")==COMP or l.get("uri","").endswith(COMP):
                        pdf.xref_set_key(l["xref"],"A",f"<< /S /URI /URI ({COMP}) >>");found+=1
            if found!=1:raise ValueError("Companion link count "+str(found))
            add_graphical_abstract_links(pdf, art/"figures"/"Graphical-abstract.svg")
            # Writer may split multiword index terms. Keep the five phrases supplied by the author.
            properties = E.fromstring(parts["docProps/core.xml"])
            metadata = pdf.metadata
            metadata["keywords"] = properties.findtext("{http://schemas.openxmlformats.org/package/2006/metadata/core-properties}keywords")
            pdf.set_metadata(metadata)
            pdf.embfile_add(COMP,(out/COMP).read_bytes(),filename=COMP,ufilename=COMP,desc="Evidence, editable vector diagrams and research reproduction code.")
            pdf.save(out/(STEM+".pdf"),garbage=4,deflate=True)
