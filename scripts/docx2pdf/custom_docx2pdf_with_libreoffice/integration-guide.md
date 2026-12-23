# DOCX to PDF Integration Guide

**Hướng dẫn tích hợp Python DOCX→PDF converter với SAP ABAP**

---

## Prerequisites

### SAP Server
- ✅ SAP NetWeaver 7.40+
- ✅ Python 3.6+ installed
- ✅ LibreOffice installed
- ✅ File system access permissions

### ABAP Objects
- ✅ `ZCL_DOCX4` - DOCX generator class
- ✅ `ZCL_DOCX2PDF` - PDF converter wrapper class
- ✅ `Z_DOCX2PDF_DEMO` - Demo program

### Python Script
- ✅ `docx2pdf.py` deployed on SAP server

---

## Setup Steps

### Step 1: Install LibreOffice on SAP Server

**Linux (SUSE - SAP common):**
```bash
sudo zypper install libreoffice
soffice --version  # Verify installation
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt install libreoffice
```

**Linux (RHEL/CentOS):**
```bash
sudo yum install libreoffice-headless
```

---

### Step 2: Deploy Python Script

1. **Copy script to SAP server:**
```bash
# Create directory
sudo mkdir -p /usr/local/bin/sap-scripts

# Copy script
sudo cp docx2pdf.py /usr/local/bin/sap-scripts/
sudo chmod +x /usr/local/bin/sap-scripts/docx2pdf.py

# Verify
python3 /usr/local/bin/sap-scripts/docx2pdf.py --help
```

2. **Test script manually:**
```bash
# Create test DOCX
echo "test" > /tmp/test.docx

# Convert
python3 /usr/local/bin/sap-scripts/docx2pdf.py /tmp/test.docx

# Check output
ls -lh /tmp/test.pdf
```

---

### Step 3: Configure SM69 External Command

1. **Go to transaction SM69**
2. **Create new command:**
   - Command name: `Z_PYTHON_DOCX2PDF`
   - Operating system: Choose your OS (e.g., `UNIX`)
   - Command: `python3`
   - Parameters: `/usr/local/bin/sap-scripts/docx2pdf.py`
   - Additional parameters allowed: ✅ **Checked**

3. **Save and test:**
   - Click "Execute" button
   - Enter test parameters: `/tmp/test.docx /tmp/test.pdf`
   - Check return code = 0

---

### Step 4: Update ZCL_DOCX2PDF Configuration

Edit method `execute_python_script` in `ZCL_DOCX2PDF`:

```abap
METHOD execute_python_script.
  " Update these paths for your system
  DATA(lv_script_path) = '/usr/local/bin/sap-scripts/docx2pdf.py'.
  DATA(lv_command) = |{ iv_docx_path } { iv_pdf_path }|.

  CALL FUNCTION 'SXPG_COMMAND_EXECUTE'
    EXPORTING
      commandname           = 'Z_PYTHON_DOCX2PDF'
      additional_parameters = lv_command
    ...
ENDMETHOD.
```

Also update `get_temp_filename` for your temp directory:
```abap
METHOD get_temp_filename.
  " Change /tmp to your system's temp directory
  rv_path = |/tmp/{ iv_prefix }_{ lv_timestamp }_{ lv_random }.{ iv_extension }|.
ENDMETHOD.
```

---

### Step 5: Test Integration

1. **Run demo program:**
   - Transaction: SE38
   - Program: `Z_DOCX2PDF_DEMO`
   - Template: `ZDOCX_EXAMPLE`
   - Format: `PDF`
   - Execute

2. **Verify output:**
   - Check for success message
   - Verify PDF file created
   - Open PDF and check content

---

## Troubleshooting

### Error: "LibreOffice not found"
**Solution:** Install LibreOffice and verify `soffice` command is in PATH

### Error: "Command not found" (SM69)
**Solution:** Check SM69 configuration, verify command name `Z_PYTHON_DOCX2PDF`

### Error: "Permission denied"
**Solution:** 
- Check file permissions: `chmod +x docx2pdf.py`
- Check temp directory permissions: `chmod 777 /tmp` (or appropriate)

### Error: "Conversion failed"
**Solution:**
- Test Python script manually
- Check LibreOffice installation
- Review SM69 execution log

### Performance Issues
**Solution:**
- LibreOffice spawns new process each time (~1-3 seconds)
- For bulk conversion, consider batch processing
- Monitor temp directory disk space

---

## Security Considerations

1. **File permissions** - Restrict access to Python script
2. **Temp directory** - Clean up old files regularly
3. **SM69 authorization** - Limit who can execute command
4. **Input validation** - Validate DOCX before conversion

---

**Setup Complete!** You can now generate PDF from Word templates in SAP.
