# The Open Educational Resources Ecosystem for the Sustainable Development Goals

**Luyao Zhang · Institute for Global Higher Education research report · December 2026**

How can institutions sustain the reuse of multimedia OER across disciplines and borders as generative AI changes how lessons are made? This repository links each historical, licensing and educational claim to the documents, decisions and code used in the report.

![From public source records through three research questions to the paper, editable graphics and 3D explorer](docs/reproduction-pipeline.svg)

[Edit the pipeline in diagrams.net](docs/reproduction-pipeline.drawio) · [Open the 24-page report drawing](docs/published-visuals.drawio) · [Look up a specific result](docs/results-index.csv)

## See the work

[![Play the 30-second research film with original animation and score](docs/film-preview.gif)](https://cdn.jsdelivr.net/gh/sunshineluyao/OER-SDGs-SoK@6f729dee40e95bbd5e2a75940d72d1f1add09f7d/space/media/oer-film.mp4)

[Play the full MP4](https://cdn.jsdelivr.net/gh/sunshineluyao/OER-SDGs-SoK@6f729dee40e95bbd5e2a75940d72d1f1add09f7d/space/media/oer-film.mp4) · [Download the same film from GitHub](https://raw.githubusercontent.com/sunshineluyao/OER-SDGs-SoK/6f729dee40e95bbd5e2a75940d72d1f1add09f7d/space/media/oer-film.mp4) · [English captions](space/media/oer-film.vtt) · [Launch the 3D explorer locally or on Hugging Face](docs/SPACE-UPLOAD.md)

<video controls playsinline preload="none" width="800" poster="space/media/film-poster.jpg" src="https://cdn.jsdelivr.net/gh/sunshineluyao/OER-SDGs-SoK@6f729dee40e95bbd5e2a75940d72d1f1add09f7d/space/media/oer-film.mp4"></video>

The animated preview plays in GitHub’s README. Select it to open the MP4 with its on-screen text. The native player in the Space also offers a separate English caption track. The interactive atlas and video run entirely from the supplied files.

## Reproduce a result

1. Choose **Code → Download ZIP** and extract it. Open a terminal in the extracted folder. The first check uses the Python 3 standard library.
2. Run `python scripts/reproduce.py`. The script checks the frozen inputs and regenerates eight result tables in build/analysis/. It validates the 178 bibliography entries, the three-way taxonomy, 12 venue examples, six lab reports, 15 table source files and 26 credited icons.
3. Try one result. Open `build/analysis/rq3_domain_counts.csv`. The direct OER / learning row contains three syntheses. The adjacent / task_performance row contains six sources. Compare with Figure 4 in the report.
4. To run the interactive exhibit, run `python -m http.server 8000 --directory space`, then open http://localhost:8000. All media and data are local.
5. To rebuild the full publication, install Python 3.12, Inkscape, LibreOffice Writer, Liberation fonts and the Python requirements. On a Debian or Ubuntu computer, the system packages are `inkscape libreoffice-writer fonts-liberation`. Then run the following.

```sh
python -m venv .venv
# macOS or Linux
source .venv/bin/activate
# Windows PowerShell uses .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python scripts/reproduce.py --full
```

Open **build/publication/** for the Word and PDF report, the companion and the three editable reproduction packs. **build/visuals/** contains native diagrams.net, SVG and vector PDF for all 24 exhibits. **build/space/** is ready to deploy. Rebuild the movie separately with `cd film && npm ci && npm run render`. It needs Node, Chromium, FFmpeg and Python. [Rendering details](film/README.md)

The final PDF was checked with LibreOffice 26.8.0.0.alpha0 (build 2c87e51e), Inkscape 1.4 and Liberation fonts. SVG and diagrams.net checks use deterministic geometry. Other office versions may paginate differently. When a check identifies a page difference, the report and its component outputs remain in build/publication for inspection.

## Follow the evidence

| Research question | Method | Where the result can be checked |
| --- | --- | --- |
| How did conditions for reuse change? | Temporal bracketing and historical source criticism | Four periods in [the source-event register](analysis/rq1_period_register.csv). |
| Which permissions and handoffs vary? | Best-fit framework synthesis and functional legal comparison | [Sixteen cases](data/public_case_register.csv), [eight handoffs](analysis/rq2_stage_evidence.csv), [component rights](analysis/rights_taxonomy.csv) and [venue practices](analysis/venue_clusters.csv). |
| Which educational claims remain untested here? | Direct versus adjacent evidence-and-gap mapping | [Eighteen coded works](data/evidence_use_matrix.csv), [domain counts](analysis/rq3_domain_counts.csv) and [six proposed studies](analysis/open_question_crosswalk.csv). |

The venue register shows what another team can learn from Scientific Data and ScienceDB, NeurIPS, SciELO Brazil, Europeana, BCcampus and other communities. The corpus supports a comparison of documented practices. It supplies no comparative ranking of jurisdictions. Appendix G distinguishes the institute’s own findings from observations this report proposes. The title records for Tong Zhang and Lie Philip Santoso differ between IGHE’s pages and Crossref. [Inspect the comparison](analysis/ighe_doi_comparison.csv)

## Source, rights and standards

The [data card](docs/DATA.md) describes selection, query history, treatment of missing observations and the limits of replay. To inspect a source, run `python scripts/query_sources.py --key MDL`. To refresh the six IGHE pages, Crossref and the archived public teaching extract, use `python scripts/query_sources.py --refresh build/live-check`. A refresh writes new observations separately from the frozen edition.

Original reproduction code uses MIT. The report and published works retain their publication terms. All icons, font files and the teaching dataset have component-specific notices. [Rights and upstream credits](THIRD_PARTY.md) · [Structured dataset metadata](dataset-metadata.jsonld) · [Citation record](CITATION.cff)

The [review and revision record](docs/REVIEW.md) explains how the NeoVand author-side workflow, NeurIPS 2026 artifact guidance, and software and data licensing references informed changes. [UNESCO-UNEVOC](https://connect.unevoc.unesco.org/home/Open+Licensing+of+Educational+Resources) · [NeurIPS 2026 handbook](https://neurips.cc/Conferences/2026/MainTrackHandbook) · [Code and Data](https://neurips.cc/public/guides/CodeSubmissionPolicy) · [Choose a License](https://choosealicense.com/) · [Benjamin et al. on the Montreal Data License](https://arxiv.org/abs/1903.12262) · [NeoVand review guide](https://github.com/NeoVand/nature-review-skill/blob/main/README.md)

[IGHE publication program](https://ighe.dukekunshan.edu.cn/our-work/) · [Deploy the Hugging Face companion](docs/SPACE-UPLOAD.md) · [Release files](https://github.com/sunshineluyao/OER-SDGs-SoK/releases)

### Regenerate the icon geometry and repository teaser

The pinned publication uses the included vector inputs. To recover those inputs from the credited originals, run the following from the repository root. The first script traces seven CC0 color renders. The second exports their editable SVG icons. The third samples the original Font Awesome curves for the native diagrams. The fourth writes the GitHub teaser as both SVG and diagrams.net XML.

```sh
python visuals/trace_icons.py visuals/originals visuals/assets
python visuals/export_icons.py
python visuals/build_license_icons.py
python scripts/build_teaser.py
```
