#!/usr/bin/env python3
"""
DOCX to PDF Converter using docx2pdf PyPI library
https://pypi.org/project/docx2pdf/
"""
import sys
from pathlib import Path
from docx2pdf import convert


def convert_docx_to_pdf(docx_path, pdf_path=None):
    """Convert DOCX to PDF using docx2pdf library"""
    docx_file = Path(docx_path)

    if not docx_file.exists():
        raise FileNotFoundError(f"DOCX file not found: {docx_path}")

    if pdf_path:
        convert(str(docx_file), str(pdf_path))
        return str(pdf_path)
    else:
        convert(str(docx_file))
        pdf_result = docx_file.with_suffix('.pdf')
        return str(pdf_result)


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python docx2pdf_pypi.py <input.docx> [output.pdf]")
        sys.exit(1)

    docx_input = sys.argv[1]
    pdf_output = sys.argv[2] if len(sys.argv) > 2 else None

    try:
        result_pdf = convert_docx_to_pdf(docx_input, pdf_output)
        print(f"Success: {result_pdf}")
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
