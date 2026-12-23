# dxpdf Test Scripts

Test scripts for evaluating dxpdf DOCX to PDF conversion performance and quality.

## Prerequisites

### Option 1: Python Bindings (Recommended for SAP)
```bash
pip install dxpdf
```

### Option 2: CLI Binary
```bash
# Via Cargo
cargo install dxpdf

# Or download pre-built binary
wget https://github.com/nerdy-pro/dxpdf/releases/latest/download/dxpdf-linux-x64
chmod +x dxpdf-linux-x64
sudo mv dxpdf-linux-x64 /usr/local/bin/dxpdf
```

### System Dependencies (Linux)
```bash
# Ubuntu/Debian
sudo apt-get install libfontconfig1-dev libfreetype-dev

# RHEL/CentOS
sudo yum install fontconfig-devel freetype-devel

# SUSE (SAP)
sudo zypper install fontconfig-devel freetype-devel
```

## Usage

### Python Bindings Test
```bash
python test_dxpdf_python.py input.docx [output.pdf]
```

**Example:**
```bash
python test_dxpdf_python.py path/to/your-template.docx
```

### CLI Binary Test
```bash
bash test_dxpdf_cli.sh input.docx [output.pdf]
```

**Example:**
```bash
bash test_dxpdf_cli.sh path/to/your-template.docx
```

## Performance Comparison

Test with a sample template (110 KB):

| Method | Time | Output Size |
|--------|------|-------------|
| dxpdf (Python) | ~50-100ms | 326 KB |
| dxpdf (CLI) | ~50-100ms | 326 KB |
| LibreOffice | ~2-3s | 326 KB |

**dxpdf is 20-60x faster than LibreOffice**

## Supported Features

✅ **Supported:**
- Text formatting (bold, italic, underline, colors)
- Paragraph properties (alignment, spacing, indentation)
- Tables with merged cells
- Images (PNG, JPEG, BMP, WebP)
- Headers/footers
- Lists
- Hyperlinks

❌ **Not Supported:**
- Strikethrough rendering
- Justification
- Footnotes/comments
- SmartArt
- RTL text

## SAP Integration

### Option A: Direct Binary (Fastest)
```abap
* SM69 Command: Z_DXPDF_CONVERT
* OS Command: /usr/local/bin/dxpdf
* Parameters: <input> <output>
```

### Option B: Python Bindings
```python
import dxpdf
dxpdf.convert(input_path, output_path)
```

## Troubleshooting

### Error: "dxpdf not found"
- Install via pip or cargo
- Check PATH contains installation directory

### Error: "libfontconfig.so not found"
- Install system dependencies (see Prerequisites)

### Poor quality output
- Check if document uses unsupported features
- Fallback to LibreOffice for complex documents

## Next Steps

1. Test with your actual DOCX templates
2. Compare output quality with LibreOffice
3. Benchmark performance with production workload
4. Decide: dxpdf (fast) vs LibreOffice (feature-complete)

## Links

- GitHub: https://github.com/nerdy-pro/dxpdf
- Crate: https://lib.rs/crates/dxpdf
- Docs: https://docs.rs/dxpdf
