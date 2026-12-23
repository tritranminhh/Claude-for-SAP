#!/usr/bin/env python3
"""
DOCX to PDF Converter using LibreOffice UNO API

Requirements:
    - LibreOffice installed
    - python3-uno package: sudo apt install python3-uno

Usage:
    python docx2pdf_uno.py input.docx [output.pdf]
"""

import sys
import os
import time
from pathlib import Path
from datetime import datetime

# Import UNO modules
try:
    import uno
    from com.sun.star.beans import PropertyValue
    from com.sun.star.connection import NoConnectException
except ImportError:
    print("ERROR: python3-uno not installed")
    print("Install with: sudo apt install python3-uno")
    sys.exit(1)


def create_property(name, value):
    """Create a PropertyValue for UNO"""
    prop = PropertyValue()
    prop.Name = name
    prop.Value = value
    return prop


def get_libreoffice_context():
    """Connect to LibreOffice or start it"""
    local_context = uno.getComponentContext()
    resolver = local_context.ServiceManager.createInstanceWithContext(
        "com.sun.star.bridge.UnoUrlResolver", local_context
    )

    # Try to connect to existing LibreOffice instance
    try:
        context = resolver.resolve(
            "uno:socket,host=localhost,port=2002;urp;StarOffice.ComponentContext"
        )
        return context
    except NoConnectException:
        # Start LibreOffice in headless mode with listener
        import subprocess
        subprocess.Popen([
            'soffice',
            '--headless',
            '--accept=socket,host=localhost,port=2002;urp;',
            '--nofirststartwizard'
        ])

        # Wait for LibreOffice to start
        time.sleep(3)

        # Try to connect again
        context = resolver.resolve(
            "uno:socket,host=localhost,port=2002;urp;StarOffice.ComponentContext"
        )
        return context


def convert_docx_to_pdf_uno(input_path, output_path=None):
    """
    Convert DOCX to PDF using UNO API with advanced options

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

    # Determine output path
    if output_path:
        output_path = Path(output_path).resolve()
    else:
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        output_path = input_path.parent / f"{input_path.stem}_{timestamp}.pdf"

    # Get LibreOffice context
    context = get_libreoffice_context()
    desktop = context.ServiceManager.createInstanceWithContext(
        "com.sun.star.frame.Desktop", context
    )

    # Load document
    input_url = input_path.as_uri()
    load_props = [create_property("Hidden", True)]

    doc = desktop.loadComponentFromURL(input_url, "_blank", 0, tuple(load_props))

    try:
        # Create FilterData with advanced options
        filter_data = [
            create_property("EmbedStandardFonts", True),
            create_property("UseTaggedPDF", True),
            create_property("ExportBookmarks", True),
            create_property("Quality", 100)
        ]

        # Create export properties
        export_props = [
            create_property("FilterName", "writer_pdf_Export"),
            create_property("FilterData", tuple(filter_data))
        ]

        # Export to PDF
        output_url = output_path.as_uri()
        doc.storeToURL(output_url, tuple(export_props))

    finally:
        doc.close(True)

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
        pdf_path = convert_docx_to_pdf_uno(input_file, output_file)
        print(f"✓ Converted: {pdf_path}")
    except Exception as e:
        print(f"✗ Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
