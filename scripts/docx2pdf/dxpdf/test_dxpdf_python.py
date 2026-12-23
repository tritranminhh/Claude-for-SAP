#!/usr/bin/env python3
"""
Test dxpdf Python bindings for DOCX to PDF conversion
"""
import sys
import time
from pathlib import Path

try:
    import dxpdf
except ImportError:
    print("ERROR: dxpdf not installed. Install with: pip install dxpdf")
    sys.exit(1)


def convert_docx_to_pdf(input_path: str, output_path: str = None) -> str:
    """Convert DOCX to PDF using dxpdf Python bindings"""
    input_file = Path(input_path)

    if not input_file.exists():
        raise FileNotFoundError(f"Input file not found: {input_path}")

    if not input_file.suffix.lower() == '.docx':
        raise ValueError(f"Input must be .docx file, got: {input_file.suffix}")

    if output_path is None:
        output_path = input_file.with_suffix('.pdf')
    else:
        output_path = Path(output_path)

    print(f"Converting: {input_file.name}")
    print(f"Output: {output_path.name}")

    # Read DOCX as bytes
    with open(input_file, 'rb') as f:
        docx_bytes = f.read()

    # Convert
    start_time = time.time()
    pdf_bytes = dxpdf.convert(docx_bytes)
    elapsed = (time.time() - start_time) * 1000

    # Write PDF
    with open(output_path, 'wb') as f:
        f.write(pdf_bytes)

    if output_path.exists():
        size_kb = output_path.stat().st_size / 1024
        print(f"✓ Success! Generated {size_kb:.1f} KB in {elapsed:.0f}ms")
        return str(output_path)
    else:
        raise RuntimeError("Conversion failed - output file not created")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python test_dxpdf_python.py <input.docx> [output.pdf]")
        sys.exit(1)

    input_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else None

    try:
        result = convert_docx_to_pdf(input_file, output_file)
        print(f"\nOutput: {result}")
    except Exception as e:
        print(f"ERROR: {e}")
        sys.exit(1)
