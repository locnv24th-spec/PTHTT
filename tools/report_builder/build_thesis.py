"""
Staged Academic Thesis Builder (supports --stage 1..6) for progressive
milestone commits on GitHub and final ~80-page A4 Word (.docx) delivery.
"""
import argparse
import sys
from pathlib import Path
from docx import Document
from docx.shared import Pt

BUILDER_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BUILDER_DIR))

from docx_helpers import reset_bookmarks, enable_update_fields_on_open, populate_estimated_pagerefs
from sec_front_ch1 import build_front_matter_and_chapter1
from sec_ch2_1_to_2_3 import build_ch2_1, build_ch2_2, build_ch2_3
from sec_ch2_4_db28 import build_ch2_4
from sec_ch2_5_end import build_ch2_5_and_conclusion

OUT_DOCX = Path(r"C:\Users\Admin\.gemini\antigravity\scratch\autoverse-enterprise\docs\BAO_CAO_DO_AN_AUTOVERSE_ENTERPRISE.docx")


def build(step: int, out_path: Path = OUT_DOCX):
    reset_bookmarks()
    doc = Document()
    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal.font.size = Pt(13)
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    normal.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    normal.paragraph_format.line_spacing = 1.5
    normal.paragraph_format.space_before = Pt(0)
    normal.paragraph_format.space_after = Pt(10)
    enable_update_fields_on_open(doc)

    # Step 1: Cover + Front Matter + Loi mo dau + Chuong 1
    build_front_matter_and_chapter1(doc, step=step)
    # Step 2 (2.1.1-2.1.4) & Step 3 (2.1.5-2.1.8)
    if step == 2:
        build_ch2_1(doc, part="a")
    elif step >= 3:
        build_ch2_1(doc, part="full")
    # Step 4 (2.2.1-2.2.2) & Step 5 (2.2.3 ERD)
    if step == 4:
        build_ch2_2(doc, part="a")
    elif step >= 5:
        build_ch2_2(doc, part="full")
    # Step 6 (2.3.1 Use Case) & Step 7 (2.3.2-2.3.4 Activity/Sequence/Class)
    if step == 6:
        build_ch2_3(doc, part="a")
    elif step >= 7:
        build_ch2_3(doc, part="full")
    # Step 8 (2.4.1-2.4.3) & Step 9 (2.4.4-2.4.5 28 Tables Data Dictionary)
    if step == 8:
        build_ch2_4(doc, part="a")
    elif step >= 9:
        build_ch2_4(doc, part="full")
    # Step 10 (2.5.1-2.5.6), Step 11 (2.5.7-2.5.11), Step 12 (Ket luan + 15 Refs)
    if step == 10:
        build_ch2_5_and_conclusion(doc, part="a")
    elif step == 11:
        build_ch2_5_and_conclusion(doc, part="b")
    elif step >= 12:
        build_ch2_5_and_conclusion(doc, part="full")

    est_pages, patched = populate_estimated_pagerefs(doc)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(out_path))
    print(f"STEP_{step}_SAVED: {out_path} ({out_path.stat().st_size} bytes, paras={len(doc.paragraphs)}, tables={len(doc.tables)}, est_pages={est_pages}, patched_pagerefs={patched})")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--step", type=int, default=None, choices=range(1, 13))
    parser.add_argument("--stage", type=int, default=None, choices=[1, 2, 3, 4, 5, 6])
    parser.add_argument("--out", type=str, default=str(OUT_DOCX))
    args = parser.parse_args()
    step = args.step if args.step is not None else ({1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 12}[args.stage or 6])
    build(step, Path(args.out))
