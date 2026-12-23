# DOCX to PDF Converter

Python script để convert DOCX sang PDF sử dụng LibreOffice headless.

## Prerequisites

**LibreOffice phải được cài đặt:**

- **Windows:** Download từ https://www.libreoffice.org/download/
- **Linux (Ubuntu/Debian):** `sudo apt install libreoffice`
- **Linux (RHEL/CentOS):** `sudo yum install libreoffice-headless`
- **Linux (SUSE):** `sudo zypper install libreoffice`
- **macOS:** `brew install libreoffice`

## Usage

### Basic Conversion

```bash
# Convert single file (output: input.pdf)
python docx2pdf.py input.docx

# Convert with custom output name
python docx2pdf.py input.docx output.pdf
```

### From Python Code

```python
from docx2pdf import convert_docx_to_pdf

# Convert file
pdf_path = convert_docx_to_pdf('input.docx')
print(f"Generated: {pdf_path}")

# Convert with custom output
pdf_path = convert_docx_to_pdf('input.docx', 'output.pdf')
```

## Integration với SAP ABAP

### Option 1: Call Python Script từ ABAP

```abap
DATA: lv_command TYPE string,
      lv_docx_path TYPE string,
      lv_pdf_path TYPE string.

lv_docx_path = '/tmp/report.docx'.
lv_pdf_path = '/tmp/report.pdf'.

" Save DOCX first
lv_docx = zcl_docx4=>get_document( iv_no_save = 'X' ... ).
" Write to file system

" Call Python script
lv_command = |python3 /path/to/docx2pdf.py { lv_docx_path } { lv_pdf_path }|.
" Execute via SM69 or SXPG_COMMAND_EXECUTE
```

### Option 2: Direct LibreOffice Call

```abap
" Call LibreOffice directly from ABAP
lv_command = |soffice --headless --convert-to pdf --outdir /tmp { lv_docx_path }|.
" Execute via SM69
```

## Features

- ✅ Automatic LibreOffice detection
- ✅ Cross-platform (Windows, Linux, macOS)
- ✅ Error handling và validation
- ✅ Preserves formatting, images, tables
- ✅ No external dependencies (chỉ cần LibreOffice)

## Troubleshooting

**Error: "LibreOffice not found"**
- Cài đặt LibreOffice
- Thêm LibreOffice vào PATH

**Error: "Conversion failed"**
- Kiểm tra DOCX file có hợp lệ không
- Kiểm tra permissions của output directory
- Xem stderr output để biết chi tiết

**Performance**
- Mỗi conversion spawn process mới (~1-3 seconds)
- Cho bulk conversion, xem xét parallel processing

## See Also

- Research document: `docx-to-pdf-research.md`
- ZABAP2DOCX README: `../../src/abap/shared/zabap2docx/README.md`
