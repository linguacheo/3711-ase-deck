"""Append the four pages from the user-designated ASE_Appendix.pptx.

Existing teammates' A-1 through A-7 remain in build_deck.py. These navigation
labels start at A-8; the original source page footers A1-A4 remain unchanged.
"""
import json

from company_economics_pptx import ROOT, source_slide

SOURCE = json.loads((ROOT / '_build/data/appendix_pptx.json').read_text(encoding='utf-8'))


def build_slides():
    return [source_slide(item) for item in SOURCE['slides']]
