# CV to PDF

Converts markdown CV files to styled PDFs using pandoc + WeasyPrint.

## Dependencies

- [pandoc](https://pandoc.org/) — install via `brew install pandoc`
- Python 3 with WeasyPrint — see setup below

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Usage

CV source files live outside this repo, one subfolder per job opening:
`<base folder>/<date> <company>/`

The PDF is generated alongside the source file in the same folder.

```bash
source .venv/bin/activate
python3 cv_to_pdf.py path/to/cv_variant.md
# → path/to/CV.pdf
```

To specify a custom output path:

```bash
python3 cv_to_pdf.py <input.md> <output.pdf>
```

## File structure

```
├── cv_to_pdf.py        # converter script
├── cv_style.css        # shared stylesheet
└── requirements.txt    # Python dependencies
```
