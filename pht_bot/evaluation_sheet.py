"""The Client Evaluation Sheet: the practice's own assessment form, filled in from dictation.

Page 1 follows the paper sheet: logo and title at the top, owner notes top left, the
evaluation down the left, horse diagrams down the right and the after care box bottom
right. Anything that doesn't fit carries on over the page.
"""

from datetime import date
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
from reportlab.platypus import (BaseDocTemplate, FrameBreak, Frame, KeepTogether, NextPageTemplate, PageTemplate,
                                Paragraph, Spacer)

from .config import Settings
from .pdfs import _esc, _text_story

# The logo and horse diagrams (logo.png, horse_left.jpg, horse_front_rear.jpg, horse_right.jpg) are looked for
# in $DATA_DIR/branding, then in pht_bot/branding. They're not in this public repository; any that are
# missing are simply left off the sheet.
PACKAGE_BRANDING = Path(__file__).parent / "branding"
INK = colors.black
FILL_HEX = "#1f4e5a"
FILL = colors.HexColor(FILL_HEX)  # what was dictated, so it reads like handwriting on the form
PAGE_W, PAGE_H = A4

# The form's sections, in order: (heading, [(field, label), ...]).
SHEET_SECTIONS = [
    ("Static & Conformation Evaluation", [
        ("neck", "Neck (cervical)"),
        ("thoracolumbar", "Thoracolumbar"),
        ("lumbosacral", "Lumbosacral"),
        ("pelvis", "Pelvis"),
        ("tlj_lsj_sij", "TLJ/LSJ/SIJ"),
        ("reflexes", "Reflexes"),
        ("asymmetries", "Asymmetries"),
    ]),
    ("Dynamic Evaluation", [
        ("neck_rom", "Neck ROM"),
        ("forelimb_rom", "Fetlock, Carpal, Elbow, Shoulder ROM"),
        ("hindlimb_flexion", "Stifle/Tarsus Flexion & Hip abduction"),
        ("walk_trot", "Walk/Trot"),
        ("back_up_circles", "Back up/Circles"),
    ]),
]
FREE_TEXT_FIELDS = {
    "owner_notes": "Signalment & Notes from Owner",
    "physio_evaluation": "Physio Evaluation",
    "aftercare": "Recommended After Care",
}
FIELD_LABELS = {**{k: label for _, items in SHEET_SECTIONS for k, label in items}, **FREE_TEXT_FIELDS}

# Page 1 layout, in points measured from the top of the page (matching the paper sheet).
LEFT_X = 28
LEFT_W = 302
LEFT_TOP = 258
NOTES_BOX = (LEFT_X, 50, 168, 138)  # x, top, width, height
DIAGRAM_X, DIAGRAM_W = 392, 185
AFTERCARE_BOX = (338, 634, 235, 190)
BOTTOM = 18


def _styles() -> dict:
    base = dict(fontName="Helvetica", textColor=INK)
    return {
        "label": ParagraphStyle("label", fontSize=10, leading=13.5, spaceAfter=2.5, **base),
        "heading": ParagraphStyle("heading", fontSize=11.5, leading=15, spaceBefore=6, spaceAfter=2, **base),
        "body": ParagraphStyle("body", fontSize=10, leading=13.5, fontName="Helvetica", textColor=FILL),
        "sub": ParagraphStyle("sub", fontSize=10, leading=13.5, fontName="Helvetica-Bold", textColor=FILL,
                              spaceBefore=3),
        "notes": ParagraphStyle("notes", fontSize=8.5, leading=10.5, fontName="Helvetica", textColor=FILL),
        "centre_heading": ParagraphStyle("centre_heading", fontSize=11.5, leading=15, alignment=TA_CENTER,
                                         spaceAfter=4, **base),
    }


def _underlined(text: str) -> str:
    return f"<u>{_esc(text)}</u>"


def _fmt(iso: str) -> str:
    return date.fromisoformat(iso[:10]).strftime("%-d %B %Y")


def signalment(horse: dict) -> str:
    """The horse's details from the records, shown before the owner's own notes."""
    parts = [p for p in (f"{horse['age']}yo" if str(horse.get("age") or "").isdigit() else horse.get("age"),
                         horse.get("breed"), horse.get("discipline")) if p]
    lines = [", ".join(parts)] if parts else []
    vet = ", ".join(v for v in (horse.get("vet_name"), horse.get("vet_practice")) if v)
    if vet:
        consent = horse.get("vet_consent_date")
        lines.append(f"Vet: {vet}" + (f" (consent {_fmt(consent)})" if consent else " (no consent on file)"))
    return "\n".join(lines)


def _free_text(content: str, s: dict) -> list:
    bullets = ParagraphStyle("b", parent=s["body"])
    return _text_story(content, {"body": bullets}, s["sub"])


def _left_story(fields: dict, s: dict) -> list:
    story = []
    for heading, items in SHEET_SECTIONS:
        story.append(Paragraph(_underlined(heading), s["heading"]))
        for key, label in items:
            value = (fields.get(key) or "").strip()
            text = f"{_esc(label)} - " + (f'<font color="{FILL_HEX}">{_esc(value)}</font>'
                                          if value else "")
            story.append(Paragraph(text, s["label"]))
    story.append(Spacer(1, 6))
    physio = (fields.get("physio_evaluation") or "").strip()
    body = _free_text(physio, s) if physio else []
    story.append(KeepTogether([Paragraph(_underlined("Physio Evaluation"), s["heading"]), *body[:2]]))
    story += body[2:]
    return story


def _fits(flowables: list, width: float, height: float) -> bool:
    total = 0.0
    for f in flowables:
        _, h = f.wrap(width, height)
        total += h + f.getSpaceBefore() + f.getSpaceAfter()
    return total <= height


def _image(c, folder: Path, name: str, x: float, top: float, width: float, max_height: float) -> float:
    """Draw a branding image scaled to `width` (or `max_height`), centred in the column. Returns its height,
    or 0 if the image isn't there."""
    path = next((p for p in (folder / name, PACKAGE_BRANDING / name) if p.exists()), None)
    if not path:
        return 0
    img = ImageReader(str(path))
    iw, ih = img.getSize()
    scale = min(width / iw, max_height / ih)
    w, h = iw * scale, ih * scale
    c.drawImage(img, x + (width - w) / 2, PAGE_H - top - h, w, h, mask="auto")
    return h


def render_evaluation_sheet(evaluation: dict, horse: dict, settings: Settings, out_path: Path) -> Path:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    s = _styles()
    branding = settings.data_dir / "branding"
    fields = evaluation.get("fields") or {}
    visit = _fmt(evaluation["visit_date"])
    name_line = settings.owner_name + (f" {settings.owner_credentials}" if settings.owner_credentials else "")

    notes_text = "\n".join(t for t in (signalment(horse), (fields.get("owner_notes") or "").strip()) if t)
    nx, ntop, nw, nh = NOTES_BOX
    notes_para = None
    for size in (8.5, 7.5):
        style = ParagraphStyle("n", parent=s["notes"], fontSize=size, leading=size * 1.25)
        candidate = Paragraph(_esc(notes_text), style)
        if candidate.wrap(nw, nh)[1] <= nh:
            notes_para = candidate
            break

    def first_page(c, doc):
        c.saveState()
        c.setFillColor(INK)
        c.setFont("Helvetica", 10.5)
        c.drawString(LEFT_X, PAGE_H - 36, "Signalment & Notes from")
        c.drawString(LEFT_X, PAGE_H - 49, "Owner:")
        c.setLineWidth(0.6)
        c.line(LEFT_X, PAGE_H - 38, LEFT_X + c.stringWidth("Signalment & Notes from", "Helvetica", 10.5), PAGE_H - 38)
        c.line(LEFT_X, PAGE_H - 51, LEFT_X + c.stringWidth("Owner:", "Helvetica", 10.5), PAGE_H - 51)
        if notes_para:
            _, h = notes_para.wrap(nw, nh)
            notes_para.drawOn(c, nx, PAGE_H - ntop - 6 - h)
        else:
            c.setFont("Helvetica-Oblique", 8.5)
            c.setFillColor(FILL)
            c.drawString(nx, PAGE_H - ntop - 16, "See notes over the page.")
            c.setFillColor(INK)

        if not _image(c, branding, "logo.png", 196, 10, 180, 96):
            c.setFont("Helvetica-Bold", 14)
            c.drawCentredString(PAGE_W / 2, PAGE_H - 70, settings.business_name)
        c.setFont("Helvetica", 10.5)
        c.drawString(422, PAGE_H - 36, "Session Date:")
        c.setFillColor(FILL)
        c.drawString(422, PAGE_H - 51, visit)
        c.setFillColor(INK)

        cx = PAGE_W / 2
        if name_line.strip():
            c.drawCentredString(cx, PAGE_H - 133, name_line)
        c.drawCentredString(cx, PAGE_H - 148, "Veterinary Physiotherapy")
        c.setFont("Helvetica-Bold", 10.5)
        c.drawCentredString(cx, PAGE_H - 166, "Client Evaluation Sheet")
        tw = c.stringWidth("Client Evaluation Sheet", "Helvetica-Bold", 10.5)
        c.line(cx - tw / 2, PAGE_H - 168, cx + tw / 2, PAGE_H - 168)

        for label, top, value in (("Horse:", 202, horse["name"]), ("Owner:", 233, horse.get("owner_name") or "")):
            c.setFont("Helvetica", 11.5)
            c.setFillColor(INK)
            c.drawString(LEFT_X, PAGE_H - top, label)
            lx = LEFT_X + c.stringWidth(label, "Helvetica", 11.5) + 1
            c.line(lx, PAGE_H - top - 2, 236, PAGE_H - top - 2)
            c.setFillColor(FILL)
            c.drawString(lx + 4, PAGE_H - top + 1, value)
        c.setFillColor(INK)

        top = 168
        top += _image(c, branding, "horse_left.jpg", DIAGRAM_X, top, DIAGRAM_W, 150)
        top += _image(c, branding, "horse_front_rear.jpg", DIAGRAM_X + 10, top - 4, DIAGRAM_W - 20, 186)
        _image(c, branding, "horse_right.jpg", DIAGRAM_X, top - 4, DIAGRAM_W, 638 - top)

        if doc.pageTemplate.id == "first_with_box":
            bx, btop, bw, bh = AFTERCARE_BOX
            c.setStrokeColor(colors.HexColor("#999999"))
            c.rect(bx, PAGE_H - btop - bh, bw, bh)
        c.restoreState()

    def later_pages(c, doc):
        c.saveState()
        _image(c, branding, "logo.png", PAGE_W - 18 * mm - 90, 12, 90, 48)
        c.setFont("Helvetica", 9)
        c.setFillColor(colors.HexColor("#444444"))
        c.drawString(18 * mm, PAGE_H - 30, f"Client Evaluation Sheet: {horse['name']}, {visit} (continued)")
        c.restoreState()

    left = Frame(LEFT_X, BOTTOM, LEFT_W, PAGE_H - LEFT_TOP - BOTTOM, id="left", leftPadding=0, rightPadding=0,
                 topPadding=0, bottomPadding=0)
    bx, btop, bw, bh = AFTERCARE_BOX
    box = Frame(bx + 8, PAGE_H - btop - bh + 6, bw - 16, bh - 12, id="aftercare", leftPadding=0, rightPadding=0,
                topPadding=6, bottomPadding=0)
    full = Frame(18 * mm, 16 * mm, PAGE_W - 36 * mm, PAGE_H - 16 * mm - 70, id="full")

    aftercare = (fields.get("aftercare") or "").strip()
    after_story = [Paragraph(_underlined("Recommended After Care"), s["centre_heading"]),
                   *(_free_text(aftercare, s) if aftercare else [])]
    left_story = _left_story(fields, s)
    if not notes_para:
        left_story = [Paragraph(_underlined("Signalment & Notes from Owner"), s["heading"]),
                      *_free_text(notes_text, s), Spacer(1, 4), *left_story]

    templates = [PageTemplate("later", [full], onPage=later_pages)]
    if _fits(after_story, box.width - 2, box.height - 8):
        # The after care box is filled first, so an overflowing left column carries on over the page.
        templates.insert(0, PageTemplate("first_with_box", [box, left], onPage=first_page))
        story = [NextPageTemplate("later"), *after_story, FrameBreak(), *left_story]
    else:
        # Too long for the box: it follows the evaluation instead, over the page if need be.
        after_story[0] = Paragraph(_underlined("Recommended After Care"), s["heading"])
        templates.insert(0, PageTemplate("first", [left], onPage=first_page))
        story = [NextPageTemplate("later"), *left_story, Spacer(1, 10), *after_story]

    doc = BaseDocTemplate(str(out_path), pagesize=A4, pageTemplates=templates,
                          title=f"Client Evaluation Sheet – {horse['name']} – {visit}",
                          author=settings.owner_name or settings.business_name)
    doc.build(story)
    return out_path
