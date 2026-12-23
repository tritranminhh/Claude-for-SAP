# DOCX to PDF Converter - PyPI Library Version

## ⚠️ IMPORTANT LIMITATION

**The `docx2pdf` PyPI library does NOT work on Linux/WSL.**

It requires **Microsoft Word** to be installed and only works on **Windows**.

Error when running on Linux:
```
docx2pdf is not implemented for linux as it requires Microsoft Word to be installed
```

## Why This Matters for SAP Integration

- SAP servers typically run on **Linux** (SUSE, RHEL, Ubuntu)
- The PyPI library cannot be used in production SAP environments
- **Recommendation:** Use the custom implementation in `scripts/docx2pdf/docx2pdf.py` which uses LibreOffice

## Comparison Results

| Feature | Custom Implementation | PyPI Library |
|---------|----------------------|--------------|
| **Linux Support** | ✅ Yes (LibreOffice) | ❌ No (needs MS Word) |
| **Windows Support** | ✅ Yes (LibreOffice) | ✅ Yes (MS Word) |
| **SAP Server Compatible** | ✅ Yes | ❌ No |
| Dependencies | LibreOffice | Microsoft Word |
| Installation | Copy script | pip install |
| Code size | ~60 lines | ~40 lines |

## Conclusion

**For SAP integration, use the custom implementation** (`scripts/docx2pdf/docx2pdf.py`) because:
1. Works on Linux (SAP server environment)
2. Uses LibreOffice (free, open-source)
3. No Microsoft Word license required
4. Already tested and working on WSL Ubuntu

The PyPI library is only suitable for Windows desktop environments with MS Word installed.
