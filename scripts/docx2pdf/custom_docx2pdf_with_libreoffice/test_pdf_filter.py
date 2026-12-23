#!/usr/bin/env python3
"""
Test LibreOffice PDF export with writer_pdf_Export filter
"""
import subprocess
import sys
from pathlib import Path

def convert_with_pdf_filter(input_path, output_path):
    """Convert using writer_pdf_Export filter"""
    input_path = Path(input_path).resolve()
    output_path = Path(output_path).resolve()
    output_dir = output_path.parent

    cmd = [
        'soffice',
        '--headless',
        '--convert-to', 'pdf:writer_pdf_Export',
        '--outdir', str(output_dir),
        str(input_path)
    ]

    print(f"Converting: {input_path.name}")
    print(f"Filter: writer_pdf_Export")

    result = subprocess.run(cmd, capture_output=True, text=True)

    if result.returncode != 0:
        raise RuntimeError(f"Conversion failed: {result.stderr}")

    # LibreOffice generates PDF with input filename
    generated_pdf = output_dir / (input_path.stem + '.pdf')

    if generated_pdf.exists():
        # Rename if needed
        if generated_pdf != output_path:
            generated_pdf.rename(output_path)
        size_kb = output_path.stat().st_size / 1024
        print(f"✓ Success! Generated {size_kb:.1f} KB")
        return str(output_path)
    else:
        raise RuntimeError(f"PDF not generated at {generated_pdf}")

if __name__ == '__main__':
    if len(sys.argv) < 3:
        print("Usage: python test_pdf_filter.py input.docx output.pdf")
        sys.exit(1)

    convert_with_pdf_filter(sys.argv[1], sys.argv[2])
