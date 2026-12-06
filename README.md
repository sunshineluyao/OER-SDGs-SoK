# The Open Educational Resources Ecosystem for the Sustainable Development Goals

Luyao Zhang · Institute for Global Higher Education · December 2026

How can communities draw on the history of open education to share, adapt and sustain resources that support learning across disciplines and countries in the age of generative AI? The review answers this question in three steps. It traces how open sharing developed, examines how teams combine and adapt publications, software, data and audiovisual materials in a lesson, and identifies what remains to be learned about educational value, local decisions and long-term support.

**Intellectual merits.** Following one open lesson across classrooms connects the economics of innovation with research on the quality of educational resources and on what students learn. A researcher can trace an edit into the version a class used, identify who authorized it and compare it with what learners later do on their own. [Read the graphical abstract and its sources](space/figures/Graphical-abstract.svg)

**Practical impacts.** Teachers can check which parts of a lesson they may adapt and assess what students learn. Partners can document whose proposals they adopted. Education bureaus can use those records and the costs of upkeep to plan support.

The faculty and student briefings connect the economics of innovation with the history of the open Web. They close with Confucius and John Dewey, whose ideas give each class a reason to pair a fresh task with reflection. [Read the argument and reproduce the four illustrations](briefings/README.md)

![From public source records through three research questions to the paper, editable graphics and 3D explorer](docs/reproduction-pipeline.svg)

[Edit the pipeline in diagrams.net](docs/reproduction-pipeline.drawio) · [Open the 24-page report drawing](docs/published-visuals.drawio) · [Look up a specific result](docs/results-index.csv)

## Watch the 30-second film

[![Play the 30-second research film with original animation and score](docs/film-preview.gif)](https://cdn.jsdelivr.net/gh/sunshineluyao/OER-SDGs-SoK@v1.2.0/space/media/oer-film.mp4)

[Play the full MP4](https://cdn.jsdelivr.net/gh/sunshineluyao/OER-SDGs-SoK@v1.2.0/space/media/oer-film.mp4) · [Download the same film from GitHub](https://raw.githubusercontent.com/sunshineluyao/OER-SDGs-SoK/v1.2.0/space/media/oer-film.mp4) · [English captions](space/media/oer-film.vtt) · [Open the live 3D OER Atlas](https://huggingface.co/spaces/zlysunshine/oer-sdgs-sok)

<video controls playsinline preload="none" width="800" poster="space/media/film-poster.jpg" src="https://cdn.jsdelivr.net/gh/sunshineluyao/OER-SDGs-SoK@v1.2.0/space/media/oer-film.mp4"></video>

Select the preview to watch the film. The live Atlas includes a narrated film with English captions and five chapter controls. Its graphical abstract and world map connect each teaching practice to the evidence behind it. Both the film and the evidence explorer run from the downloaded files.

## Contribute a classroom case

Faculty can propose an open lesson to teach with a colleague in another discipline or country. Students can contribute a local example, a translation or an alternative explanation. In a public GitHub issue, link to the lesson, describe one change and tell us what another learner could try. If you have taught it, share an observation in your own words. [Propose a classroom case](https://github.com/sunshineluyao/OER-SDGs-SoK/issues/new)

## Reproduce a result

1. **Get the files.** Choose Code → Download ZIP, extract the archive and open a terminal in the extracted folder. The first check needs Python 3.
2. **Rebuild the findings.** Run `python scripts/reproduce.py` to check the frozen inputs and regenerate eight result tables in `build/analysis/`. The command also verifies citation links and the 40 credited icons against the release records.
3. **Check a finding.** Open `build/analysis/rq3_domain_counts.csv` and compare it with Figure 4. Three direct OER syntheses inform learning. All six sources in the task-performance column come from adjacent research.
4. **Open the explorer.** Run `python -m http.server 8000 --directory space` and open http://localhost:8000. Choose a media type, discipline and legal setting to inspect a proposed reuse.
5. **Rebuild the report.** Install Python 3.12, Inkscape, LibreOffice Writer and the Liberation fonts. On Debian or Ubuntu, the system packages are `inkscape libreoffice-writer fonts-liberation`. Then run the commands below.

```sh
python -m venv .venv
# macOS or Linux
source .venv/bin/activate
# Windows PowerShell uses .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python scripts/reproduce.py --full
```

Open `build/publication/` for the Word and PDF report, the companion and the three editable reproduction packs. `build/visuals/` contains native diagrams.net, SVG and vector PDF for all 24 exhibits. `build/space/` is ready to deploy. Rebuild the movie separately with `cd film && npm ci && npm run render`. It needs Node, Chromium, FFmpeg and Python. [Rendering details](film/README.md)

The final PDF was checked with LibreOffice 26.8.0.0.alpha0 (build 2c87e51e), Inkscape 1.4 and Liberation fonts. SVG and diagrams.net checks use deterministic geometry. Other office versions may paginate differently. When a check identifies a page difference, the report and its component outputs remain in build/publication for inspection.

## Follow the evidence

| Research question | Method | Where the result can be checked |
| --- | --- | --- |
| How did the OER ecosystem evolve from 1999 to 2025, and how did its technologies, institutions and communities shape sharing across disciplines and borders? | Temporal bracketing and historical source criticism | Four periods in [the source-event register](analysis/rq1_period_register.csv). |
| How do teams design, produce, license, adapt and maintain multimedia OER across disciplines and countries, and where can automation assist? | Best-fit framework synthesis and functional legal comparison | [Sixteen cases](data/public_case_register.csv), [eight handoffs](analysis/rq2_stage_evidence.csv), [component rights](analysis/rights_taxonomy.csv) and [venue practices](analysis/venue_clusters.csv). |
| What questions about the educational value, governance and sustainability of OER remain open as generative AI changes education? | Direct versus adjacent evidence-and-gap mapping | [Eighteen coded works](data/evidence_use_matrix.csv), [domain counts](analysis/rq3_domain_counts.csv) and [six proposed studies](analysis/open_question_crosswalk.csv). |

The venue register gives an example for each media type. A reader can look to Scientific Data for repository guidance, NeurIPS for artifact documentation or Europeana for rights statements on individual objects. The geographical labels identify where a practice is documented. Appendix G connects six IGHE reports to proposed observations and records two discrepancies between publisher and registry titles. [Compare the IGHE records](analysis/ighe_doi_comparison.csv)

The citation audit lists all 191 sources, where each appears in the manuscript and tables, what it supports, and how its identity was checked. [Read the audit](docs/CITATION-AUDIT.md) · [Download the source-by-source register](docs/citation-audit.csv)

## Source, rights and standards

The [data card](docs/DATA.md) describes selection, query history, treatment of missing observations and the limits of replay. To inspect a source, run `python scripts/query_sources.py --key MDL`. To refresh the six IGHE pages, Crossref and the archived public teaching extract, use `python scripts/query_sources.py --refresh build/live-check`. A refresh writes new observations separately from the frozen edition. To check the current source URL for one citation, run `python scripts/refresh_citations.py --key CU25 --out build/citation-check.json`. Use `--all` in place of `--key CU25` to check all 191 evidence URLs.

Original reproduction code uses MIT. The report and published works retain their publication terms. All icons, font files and the teaching dataset have component-specific notices. [Rights and upstream credits](THIRD_PARTY.md) · [Structured dataset metadata](dataset-metadata.jsonld) · [Citation record](CITATION.cff)

The [review and revision record](docs/REVIEW.md) explains how the NeoVand author-side workflow, NeurIPS 2026 artifact guidance, and software and data licensing references informed changes. [UNESCO-UNEVOC](https://connect.unevoc.unesco.org/home/Open+Licensing+of+Educational+Resources) · [NeurIPS 2026 handbook](https://neurips.cc/Conferences/2026/MainTrackHandbook) · [Code and Data](https://neurips.cc/public/guides/CodeSubmissionPolicy) · [Choose a License](https://choosealicense.com/) · [Benjamin et al. on the Montreal Data License](https://arxiv.org/abs/1903.12262) · [NeoVand review guide](https://github.com/NeoVand/nature-review-skill/blob/main/README.md)

[IGHE publication program](https://ighe.dukekunshan.edu.cn/our-work/) · [Update or run the Hugging Face companion](docs/SPACE-UPLOAD.md) · [Release files](https://github.com/sunshineluyao/OER-SDGs-SoK/releases)

### Regenerate the icon geometry and repository teaser

The pinned publication uses the included vector inputs. To recover those inputs from the credited originals, run the following from the repository root. The first script traces seven CC0 color renders. The second exports their editable SVG icons. The next two scripts convert Font Awesome and Microsoft Fluent Emoji paths into editable diagram elements. The last command writes the GitHub pipeline figure as SVG and diagrams.net XML.

```sh
python visuals/trace_icons.py visuals/originals visuals/assets
python visuals/export_icons.py
python visuals/build_license_icons.py
python visuals/fluent.py
python scripts/build_teaser.py
```
