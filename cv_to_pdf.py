#!/usr/bin/env python3
"""
cv_to_pdf.py — Convert a markdown CV to a styled PDF.

Usage:
    python cv_to_pdf.py <input.md> [output.pdf]

If output path is omitted, the PDF is saved alongside the input file.

Examples:
    python cv_to_pdf.py input/CV_variant.md
    python cv_to_pdf.py input/CV_variant.md output/CV_variant.pdf

Requirements:
    - pandoc
    - weasyprint (pip install -r requirements.txt)
    - cv_style.css in the same directory as this script
"""

import subprocess
import sys
import os

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
CSS_FILE = os.path.join(SCRIPT_DIR, 'cv_style.css')


def convert(input_md: str, output_pdf: str) -> None:
    if not os.path.exists(input_md):
        print(f"Error: input file not found: {input_md}")
        sys.exit(1)

    if not os.path.exists(CSS_FILE):
        print(f"Error: stylesheet not found: {CSS_FILE}")
        sys.exit(1)

    cmd = [
        'pandoc', input_md,
        '-o', output_pdf,
        '--pdf-engine=weasyprint',
        '--css', CSS_FILE,
        '--standalone',
    ]

    result = subprocess.run(cmd, capture_output=True, text=True)

    if result.returncode != 0:
        print(f"Error during conversion:\n{result.stderr}")
        sys.exit(1)

    print(f"PDF saved to: {output_pdf}")


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)

    input_md = sys.argv[1]

    if len(sys.argv) >= 3:
        output_pdf = sys.argv[2]
    else:
        input_dir = os.path.dirname(os.path.abspath(input_md))
        output_pdf = os.path.join(input_dir, 'CV Tom Klaasen.pdf')

    convert(input_md, output_pdf)


if __name__ == '__main__':
    main()
