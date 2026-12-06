"""Export two self-contained reading copies from the release report and its references."""
import json
from pathlib import Path
import subprocess
import tempfile
from zipfile import ZIP_DEFLATED, ZipFile

import fitz
from lxml import etree as ET

ROOT = Path(__file__).resolve().parents[1]
REPORT = "IGHE-OER-Ecosystem-Publication"
SUMMARY = "IGHE-OER-Executive-and-Graphical-Summary"
GLOSSARY = "IGHE-OER-Glossary"
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
R = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"


def write_summary(output, sources):
    with fitz.open(output / (REPORT + ".pdf")) as report, fitz.open() as summary:
        start = next(i for i, page in enumerate(report)
                     if page.get_text().lstrip().startswith("EXECUTIVE SUMMARY"))
        if not report[start + 1].get_text().lstrip().startswith("Graphical abstract"):
            raise ValueError("The executive summary and graphical abstract should be consecutive pages.")
        summary.insert_pdf(report, from_page=start, to_page=start + 1, links=False)
        for index in range(2):
            page = report[start + index]
            output_page = summary[index]
            characters = [(char["c"], (fitz.Rect(char["bbox"]).tl + fitz.Rect(char["bbox"]).br) * 0.5)
                          for block in page.get_text("rawdict")["blocks"]
                          for line in block.get("lines", [])
                          for span in line["spans"]
                          for char in span["chars"]]
            for link in page.get_links():
                rect = link["from"]
                if link["kind"] == fitz.LINK_URI:
                    url = link["uri"]
                elif link["kind"] == fitz.LINK_GOTO:
                    label = "".join(char for char, center in characters if center in rect).strip()
                    if not label.isdecimal() or int(label) not in sources:
                        raise ValueError(f"Unrecognized bibliography link in summary: {label!r}")
                    url = sources[int(label)]
                else:
                    raise ValueError("Unknown link type in executive or graphical summary")
                output_page.insert_link({"kind": fitz.LINK_URI, "from": rect, "uri": url})
        metadata = report.metadata
        metadata["title"] = "The OER Ecosystem for the Sustainable Development Goals | Executive and graphical summary"
        summary.set_metadata(metadata)
        summary.save(output / (SUMMARY + ".pdf"), garbage=4, deflate=True)


def write_glossary(output, sources):
    # Typeset the original six native tables without adjoining appendix or bibliography text.
    with tempfile.TemporaryDirectory() as folder:
        work = Path(folder)
        with ZipFile(output / (REPORT + ".docx")) as original:
            document = ET.fromstring(original.read("word/document.xml"))
            relationships = ET.fromstring(original.read("word/_rels/document.xml.rels"))
            body = document.find(W + "body")
            active = False
            selected = []
            for child in list(body):
                label = "".join(node.text or "" for node in child.iter(W + "t"))
                if label == "Appendix H Glossary for readers":
                    active = True
                if label == "Endnotes and references":
                    active = False
                if child.tag == W + "sectPr":
                    child.find(W + "pgNumType").set(W + "start", "1")
                    for first_page in child.findall(W + "titlePg"):
                        child.remove(first_page)
                elif active:
                    selected.append(child)
                else:
                    body.remove(child)
            if len(body.findall(W + "tbl")) != 6:
                raise ValueError("Expected the six native glossary tables")
            for section in selected:
                for link in section.iter(W + "hyperlink"):
                    anchor = link.get(W + "anchor", "")
                    if anchor.startswith("ref_"):
                        number = int(anchor[4:])
                        identifier = "rIdGlossarySource" + str(number)
                        if not any(item.get("Id") == identifier for item in relationships):
                            entry = ET.SubElement(relationships, relationships[0].tag)
                            entry.attrib.update({"Id": identifier, "Type": R[1:-1] + "/hyperlink",
                                                 "Target": sources[number], "TargetMode": "External"})
                        del link.attrib[W + "anchor"]
                        link.set(R + "id", identifier)
            replacements = {"word/document.xml": document,
                            "word/_rels/document.xml.rels": relationships}
            with ZipFile(work / (GLOSSARY + ".docx"), "w", ZIP_DEFLATED) as archive:
                for name in original.namelist():
                    content = (ET.tostring(replacements[name], encoding="UTF-8", xml_declaration=True,
                                           standalone=True) if name in replacements else original.read(name))
                    archive.writestr(name, content)
        subprocess.run(["soffice", "-env:UserInstallation=" + (work / "profile").as_uri(), "--headless",
                        "--convert-to", "pdf", "--outdir", str(work), str(work / (GLOSSARY + ".docx"))],
                       check=True, stdout=subprocess.DEVNULL)
        with fitz.open(work / (GLOSSARY + ".pdf")) as pdf:
            metadata = pdf.metadata
            metadata["title"] = "The OER Ecosystem for the Sustainable Development Goals | Glossary for readers"
            pdf.set_metadata(metadata)
            pdf.save(output / (GLOSSARY + ".pdf"), garbage=4, deflate=True)


def build(output):
    sources = {row["number"]: row["url"]
               for row in json.loads((ROOT / "data/references_numbered.json").read_text())}
    write_summary(output, sources)
    write_glossary(output, sources)
