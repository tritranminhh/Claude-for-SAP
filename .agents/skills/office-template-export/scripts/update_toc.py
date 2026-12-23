# -*- coding: utf-8 -*-
"""
update_toc.py -- recompute a Word document's Table of Contents (and every field:
PAGEREF, PAGE, NUMPAGES ...) *headless*, without a human opening Word.

Why this exists: export_docx only flags the file so Word refreshes fields when a
user opens it. When you need the numbers baked in right now (e.g. to render a PDF
on a server, or hand off a finished file), you must let a layout engine paginate.
This uses Microsoft Word via COM automation -- Windows + Word required.

    python update_toc.py FILE.docx [FILE2.docx ...]

Dependency: pip install pywin32
Fallback when Word is absent: LibreOffice can do it via a macro (not implemented
here) -- see reference/template_authoring.md.

Caveats:
  - Windows + Microsoft Word only. COM automation can stall if an interactive
    Word instance is showing a modal dialog; close open Word windows first, or
    run on a machine with no interactive Word session.
  - This launches its OWN Word process and quits it. Never force-kill Word by
    image name (taskkill /IM WINWORD.EXE) to clean up -- that also closes the
    user's open documents. Let word.Quit() (in the finally block) do it.
"""
import os
import sys

# Word enum constants (avoid needing the generated typelib)
WD_ALERTS_NONE = 0          # wdAlertsNone
WD_DO_NOT_SAVE = 0          # wdDoNotSaveChanges
WD_STORY_MAIN = 1           # wdMainTextStory (not strictly needed; we iterate all)
MSO_SEC_FORCE_DISABLE = 3   # msoAutomationSecurityForceDisable (block macros)


def strip_update_fields_flag(path):
    """Remove <w:updateFields> from settings.xml.

    Critical: a file carrying that flag makes Word pop an "update the fields in
    this document?" dialog *during Open*, before automation regains control --
    DisplayAlerts can't suppress it, so the COM call hangs forever. We're about
    to update the fields here anyway, so the flag is now redundant; dropping it
    both prevents the hang and stops the human getting prompted later.
    """
    from docx import Document
    from docx.oxml.ns import qn
    doc = Document(path)
    settings = doc.settings.element
    el = settings.find(qn("w:updateFields"))
    if el is not None:
        settings.remove(el)
        doc.save(path)


def update_one(word, path):
    """Open a single document, update all TOCs + fields in every story, save."""
    full = os.path.abspath(path)
    if not os.path.exists(full):
        raise FileNotFoundError(full)
    strip_update_fields_flag(full)   # avoid the on-open "update fields?" hang
    # Open non-interactively: no recent-files entry, no format-conversion prompt.
    # (The document itself is trusted local content we just produced.)
    doc = word.Documents.Open(full, ConfirmConversions=False,
                              AddToRecentFiles=False, Visible=False)
    try:
        # 1) rebuild every Table of Contents (and TOA/TOF if present)
        for i in range(1, doc.TablesOfContents.Count + 1):
            doc.TablesOfContents(i).Update()
        # 2) refresh fields in EVERY story range (body + headers/footers/textboxes)
        story = doc.StoryRanges.Item(WD_STORY_MAIN)
        while story is not None:
            story.Fields.Update()
            story = story.NextStoryRange
        doc.Save()
    finally:
        doc.Close(WD_DO_NOT_SAVE)  # already saved; avoid a second prompt
    return full


def main(paths):
    try:
        import win32com.client  # pip install pywin32
    except ImportError:
        print("ERROR: pywin32 not installed. Run: pip install pywin32", file=sys.stderr)
        return 2

    try:
        word = win32com.client.DispatchEx("Word.Application")
    except Exception as e:  # noqa: BLE001 - Word not installed / COM unavailable
        print("ERROR: cannot start Microsoft Word via COM "
              "(is Word installed on this Windows machine?): " + str(e), file=sys.stderr)
        return 2

    word.Visible = False
    word.DisplayAlerts = WD_ALERTS_NONE
    try:
        word.AutomationSecurity = MSO_SEC_FORCE_DISABLE  # never auto-run macros
    except Exception:  # noqa: BLE001 - older Word may not expose it
        pass
    rc = 0
    try:
        for p in paths:
            try:
                out = update_one(word, p)
                print("TOC updated ->", out)
            except Exception as e:  # noqa: BLE001 - report per-file, keep going
                print("ERROR updating " + p + ": " + str(e), file=sys.stderr)
                rc = 1
    finally:
        word.Quit()
    return rc


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1:]))
