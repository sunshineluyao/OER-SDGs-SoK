# IGHE OER figures reproduction

The report has nine figures and fifteen native Word tables. Open a .drawio file in diagrams.net to edit its elements. SVG and PDF preserve the vector geometry. Each table also has a UTF-8 CSV. The full library of source assets has per-file creator, source, transformation and terms.

With Python 3, install the pinned packages and rebuild from this directory. Inkscape is required for the PDF flag.

```sh
python -m pip install -r source/requirements.txt
python source/build.py --only figures --output rebuilt --pdf
```

The credits and component terms are in source/licenses/. A SHA-256 manifest covers this archive.
