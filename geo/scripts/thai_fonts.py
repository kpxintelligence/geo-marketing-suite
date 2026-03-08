#!/usr/bin/env python3
"""
Thai + English Font Registration for ReportLab PDF Reports.
Uses Sathu (body) + Krungthep (bold/heading) on macOS for correct Thai rendering.
Falls back to Noto Sans Thai or Helvetica.
"""

import os
import sys

from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

# Font name constants — use these in all report code
FONT_THAI = "Sathu"
FONT_THAI_BOLD = "Krungthep"
FONT_THAI_LIGHT = "Sathu"
FONT_EN = "Helvetica"
FONT_EN_BOLD = "Helvetica-Bold"

_registered = False


def register_thai_fonts():
    """Register Thai-capable fonts with ReportLab. Call once before generating PDFs."""
    global _registered, FONT_THAI, FONT_THAI_BOLD, FONT_THAI_LIGHT
    if _registered:
        return True

    # Strategy 1: macOS Sathu (body) + Krungthep (bold/heading)
    # These fonts have the best Thai character composition in ReportLab
    sathu_path = "/System/Library/Fonts/Supplemental/Sathu.ttf"
    krungthep_path = "/System/Library/Fonts/Supplemental/Krungthep.ttf"
    if os.path.exists(sathu_path) and os.path.exists(krungthep_path):
        try:
            pdfmetrics.registerFont(TTFont("Sathu", sathu_path))
            pdfmetrics.registerFont(TTFont("Krungthep", krungthep_path))
            FONT_THAI = "Sathu"
            FONT_THAI_BOLD = "Krungthep"
            FONT_THAI_LIGHT = "Sathu"
            _registered = True
            return True
        except Exception:
            pass

    # Strategy 2: Noto Sans Thai (if user has installed it)
    noto_paths = [
        os.path.expanduser("~/.claude/skills/geo/fonts/NotoSansThai-Regular.ttf"),
        "/Library/Fonts/NotoSansThai-Regular.ttf",
        os.path.expanduser("~/Library/Fonts/NotoSansThai-Regular.ttf"),
    ]
    noto_bold_paths = [
        os.path.expanduser("~/.claude/skills/geo/fonts/NotoSansThai-Bold.ttf"),
        "/Library/Fonts/NotoSansThai-Bold.ttf",
        os.path.expanduser("~/Library/Fonts/NotoSansThai-Bold.ttf"),
    ]

    for reg_path in noto_paths:
        if os.path.exists(reg_path):
            try:
                pdfmetrics.registerFont(TTFont("NotoThai", reg_path))
                for bold_path in noto_bold_paths:
                    if os.path.exists(bold_path):
                        pdfmetrics.registerFont(TTFont("NotoThai-Bold", bold_path))
                        break
                else:
                    pdfmetrics.registerFont(TTFont("NotoThai-Bold", reg_path))
                FONT_THAI = "NotoThai"
                FONT_THAI_BOLD = "NotoThai-Bold"
                FONT_THAI_LIGHT = "NotoThai"
                _registered = True
                return True
            except Exception:
                continue

    # Strategy 3: Fallback — Helvetica (Thai won't render but won't crash)
    print("WARNING: No Thai font found. Thai text will not render correctly.", file=sys.stderr)
    print("On macOS, Sathu.ttf and Krungthep.ttf should be in /System/Library/Fonts/Supplemental/", file=sys.stderr)
    FONT_THAI = "Helvetica"
    FONT_THAI_BOLD = "Helvetica-Bold"
    FONT_THAI_LIGHT = "Helvetica"
    _registered = True
    return False
