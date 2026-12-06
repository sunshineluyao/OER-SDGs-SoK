# IGHE OER figures reproduction

The report has nine figures and fifteen native Word tables. Open a .drawio file in diagrams.net to edit its elements. SVG and PDF preserve the vector geometry. Each table also has a UTF-8 CSV. The full library of source assets has per-file creator, source, transformation and terms.

With Python 3, install the pinned packages and rebuild from this directory. Inkscape is required for the PDF flag.

```sh
python -m pip install -r source/requirements.txt
python source/build.py --only figures --output rebuilt --pdf
```

The credits and component terms are in source/licenses/. A SHA-256 manifest covers this archive.

The graphical abstract and Figures 3 and G1 use new dimensional symbols. To regenerate their geometry from the original SVGs, run `python source/fluent.py`. The 14 Fluent Emoji works are individually identified in `source/data/asset-credits.csv`.
