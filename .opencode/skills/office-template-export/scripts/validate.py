# -*- coding: utf-8 -*-
"""
validate.py -- check an output file: any unfilled {{...}} placeholders left?

    python validate.py FILE.docx|xlsx|pptx

Exit code 0 if clean, 1 if placeholders remain (they are printed).
Use this as a QA step after filling, to catch tags the data forgot to cover.
"""
import sys
import re
import zipfile

LEFT = re.compile(r"\{\{")
TOKEN = re.compile(r"\{\{[^}]{0,80}\}\}")


def scan_zip_xml(path):
    found = set()
    with zipfile.ZipFile(path) as z:
        for name in z.namelist():
            if name.endswith(".xml") or name.endswith(".rels"):
                try:
                    data = z.read(name).decode("utf-8", "ignore")
                except Exception:
                    continue
                for m in TOKEN.finditer(data):
                    found.add(m.group(0))
    return found


def main():
    if len(sys.argv) < 2:
        print("Usage: python validate.py FILE", file=sys.stderr)
        sys.exit(2)
    path = sys.argv[1]
    leftovers = scan_zip_xml(path)
    if leftovers:
        print("WARNING: unfilled placeholders (" + str(len(leftovers)) + "):")
        for t in sorted(leftovers):
            print("   " + t)
        sys.exit(1)
    print("[validate] clean - no {{...}} placeholders in the file.")
    sys.exit(0)


if __name__ == "__main__":
    main()
