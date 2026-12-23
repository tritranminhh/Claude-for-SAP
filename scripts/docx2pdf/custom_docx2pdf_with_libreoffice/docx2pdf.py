#!/usr/bin/env python3
"""
DOCX to PDF Converter using LibreOffice Headless

Requirements:
    - LibreOffice installed (soffice or libreoffice command available)

Usage:
    python docx2pdf.py input.docx
    python docx2pdf.py input.docx output.pdf
    python docx2pdf.py --batch *.docx
"""

import subprocess
import sys
import os
from pathlib import Path
from datetime import datetime


def find_libreoffice():
    """Find LibreOffice executable"""
    commands = ['soffice', 'libreoffice', 'libreoffice.exe', 'soffice.exe']

    for cmd in commands:
        try:
            subprocess.run([cmd, '--version'],
                         capture_output=True,
                         check=True)
            return cmd
        except (subprocess.CalledProcessError, FileNotFoundError):
            continue

    raise RuntimeError(
        "LibreOffice not found. Please install LibreOffice:\n"
        "  Windows: https://www.libreoffice.org/download/\n"
        "  Linux: sudo apt install libreoffice (or yum/zypper)\n"
        "  macOS: brew install libreoffice"
    )


def convert_docx_to_pdf(input_path, output_path=None):
    """
    Convert DOCX to PDF using LibreOffice headless

    Args:
        input_path: Path to input DOCX file
        output_path: Path to output PDF file (optional)

    Returns:
        Path to generated PDF file
    """
    input_path = Path(input_path).resolve()

    if not input_path.exists():
        raise FileNotFoundError(f"Input file not found: {input_path}")

    if input_path.suffix.lower() != '.docx':
        raise ValueError(f"Input must be .docx file: {input_path}")

    # Determine output
    if output_path:
        output_path = Path(output_path).resolve()
        output_dir = output_path.parent
    else:
        output_dir = input_path.parent
        # Add timestamp to filename
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        output_path = input_path.parent / f"{input_path.stem}_{timestamp}.pdf"

    # Find LibreOffice
    soffice = find_libreoffice()

    # Convert
    cmd = [
        soffice,
        '--headless',
        '--convert-to', 'pdf:writer_pdf_Export',
        '--outdir', str(output_dir),
        str(input_path)
    ]

    result = subprocess.run(cmd, capture_output=True, text=True)

    if result.returncode != 0:
        raise RuntimeError(
            f"Conversion failed:\n"
            f"  Command: {' '.join(cmd)}\n"
            f"  Error: {result.stderr}"
        )

    # LibreOffice generates PDF with input filename
    generated_pdf = output_dir / (input_path.stem + '.pdf')

    # Rename to target path if different
    if generated_pdf.exists() and generated_pdf != output_path:
        generated_pdf.rename(output_path)

    # Verify output
    if not output_path.exists():
        raise RuntimeError(f"PDF not generated: {output_path}")

    return output_path


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)

    input_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else None

    try:
        pdf_path = convert_docx_to_pdf(input_file, output_file)
        print(f"✓ Converted: {pdf_path}")
    except Exception as e:
        print(f"✗ Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
