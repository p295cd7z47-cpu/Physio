"""PDF generation for invoices, rehab programmes and assessment reports."""

from datetime import date
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import KeepTogether, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

from .config import Settings
from .db import pence_to_str

BRAND = colors.HexColor("#1f4e5a")


def _styles():
    base = getSampleStyleSheet()
    return {
        "title": ParagraphStyle("title", parent=base["Title"], textColor=BRAND, alignment=0, fontSize=20),
        "h2": ParagraphStyle("h2", parent=base["Heading2"], textColor=BRAND),
        "body": ParagraphStyle("body", parent=base["BodyText"], fontSize=10, leading=14),
        "small": ParagraphStyle("small", parent=base["BodyText"], fontSize=9, leading=12,
                                textColor=colors.HexColor("#444444")),
    }


def _esc(text: str | None) -> str:
    text = text or ""
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("\n", "<br/>")


def _fmt_date(iso: str) -> str:
    return date.fromisoformat(iso[:10]).strftime("%-d %B %Y")


def _text_story(content: str, s: dict, heading_style: ParagraphStyle) -> list:
    """Plain text to flowables: '#' lines become headings, '-', '*' or '•' lines become bullet points."""
    bullet = ParagraphStyle("bullet", parent=s["body"], leftIndent=12, bulletIndent=2)
    story = []
    for line in content.splitlines():
        stripped = line.strip()
        if not stripped:
            story.append(Spacer(1, 3 * mm))
        elif stripped.startswith("#"):
            story.append(Paragraph(_esc(stripped.lstrip("#").strip()), heading_style))
        elif stripped[:1] in "-*•":
            story.append(Paragraph(_esc(stripped[1:].strip()), bullet, bulletText="•"))
        else:
            story.append(Paragraph(_esc(stripped), s["body"]))
    return story


def _business_lines(settings: Settings) -> list[str]:
    lines = [f"<b>{_esc(settings.business_name)}</b>"]
    for extra in (settings.owner_name, settings.business_address, settings.business_phone,
                  settings.business_email):
        if extra:
            lines.append(_esc(extra))
    return lines


def render_invoice(invoice: dict, settings: Settings, out_path: Path) -> Path:
    """Create a UK-style invoice PDF (not VAT registered, so no VAT lines)."""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    s = _styles()
    doc = SimpleDocTemplate(str(out_path), pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm,
                            topMargin=16 * mm, bottomMargin=16 * mm,
                            title=f"Invoice {invoice['number']}", author=settings.business_name)
    story = []

    from_lines = _business_lines(settings)

    to_lines = [f"<b>{_esc(invoice['owner_name'])}</b>"]
    if invoice.get("owner_address"):
        to_lines.append(_esc(invoice["owner_address"]))

    header = Table(
        [[Paragraph("INVOICE", s["title"]), Paragraph("<br/>".join(from_lines), s["body"])]],
        colWidths=[85 * mm, 89 * mm],
    )
    header.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP")]))
    story += [header, Spacer(1, 8 * mm)]

    meta = Table(
        [[Paragraph("<b>Bill to</b><br/>" + "<br/>".join(to_lines), s["body"]),
          Paragraph(f"<b>Invoice number:</b> {_esc(invoice['number'])}<br/>"
                    f"<b>Invoice date:</b> {_fmt_date(invoice['issue_date'])}<br/>"
                    f"<b>Payment due:</b> {_fmt_date(invoice['due_date'])}", s["body"])]],
        colWidths=[87 * mm, 87 * mm],
    )
    meta.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP")]))
    story += [meta, Spacer(1, 8 * mm)]

    rows = [["Description", "Amount"]]
    for item in invoice["items"]:
        desc = item["description"]
        if item.get("horse_name") and item["horse_name"].lower() not in desc.lower():
            desc = f"{desc} ({item['horse_name']})"
        rows.append([Paragraph(_esc(desc), s["body"]), pence_to_str(item["amount_pence"])])
    rows.append([Paragraph("<b>Total due</b>", s["body"]), pence_to_str(invoice["total_pence"])])

    table = Table(rows, colWidths=[134 * mm, 40 * mm])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), BRAND),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("ALIGN", (1, 0), (1, -1), "RIGHT"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LINEBELOW", (0, 1), (-1, -2), 0.25, colors.HexColor("#cccccc")),
        ("LINEABOVE", (0, -1), (-1, -1), 1, BRAND),
        ("FONTNAME", (1, -1), (1, -1), "Helvetica-Bold"),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]))
    story += [table, Spacer(1, 10 * mm)]

    pay = ["<b>How to pay</b>"]
    if settings.bank_account_number:
        pay.append(f"Bank transfer to: {_esc(settings.bank_account_name or settings.business_name)}")
        pay.append(f"Sort code: {_esc(settings.bank_sort_code)} &nbsp;&nbsp; "
                   f"Account number: {_esc(settings.bank_account_number)}")
        pay.append(f"Please use <b>{_esc(invoice['number'])}</b> as the payment reference.")
    else:
        pay.append(f"Please quote {_esc(invoice['number'])} when paying.")
    story.append(Paragraph("<br/>".join(pay), s["body"]))
    if invoice.get("notes"):
        story += [Spacer(1, 6 * mm), Paragraph(_esc(invoice["notes"]), s["small"])]
    story += [Spacer(1, 10 * mm), Paragraph("Thank you for your custom.", s["small"])]

    doc.build(story)
    return out_path


def render_rehab(title: str, horse_name: str, owner_name: str, content: str,
                 settings: Settings, out_path: Path, issued: date | None = None) -> Path:
    """A simple, printable rehab programme. `content` is plain text; lines starting
    with '#' become headings and lines starting with '-' or '*' become bullet points."""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    s = _styles()
    doc = SimpleDocTemplate(str(out_path), pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm,
                            topMargin=16 * mm, bottomMargin=16 * mm, title=title,
                            author=settings.business_name)
    issued = issued or date.today()
    story = [
        Paragraph(_esc(title), s["title"]),
        Paragraph(f"<b>Horse:</b> {_esc(horse_name)} &nbsp;&nbsp; <b>Owner:</b> {_esc(owner_name)} "
                  f"&nbsp;&nbsp; <b>Date:</b> {issued.strftime('%-d %B %Y')}", s["body"]),
        Spacer(1, 6 * mm),
    ]
    story += _text_story(content, s, s["h2"])
    contact = settings.business_phone or settings.business_email
    footer = (f"If you have any concerns, or your horse's condition changes, stop the programme and "
              f"contact {_esc(settings.owner_name or settings.business_name)}"
              + (f" on {_esc(contact)}" if contact else "") + " or your vet.")
    story += [Spacer(1, 8 * mm), Paragraph(footer, s["small"]),
              Paragraph(_esc(settings.business_name), s["small"])]
    doc.build(story)
    return out_path


EVALUATION_HEADINGS = (
    ("reason", "Reason for visit"),
    ("history", "History"),
    ("observations", "Observations"),
    ("findings", "Findings"),
    ("treatment", "Treatment given"),
    ("recommendations", "Rehab recommendations"),
    ("next_steps", "Next steps"),
)


def render_evaluation(evaluation: dict, horse: dict, settings: Settings, out_path: Path) -> Path:
    """An assessment report for the owner: horse, owner and vet details, then one section per part of the
    assessment. Section text uses the same plain-text format as rehab programmes; empty sections are left out."""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    s = _styles()
    subheading = ParagraphStyle("subheading", parent=s["body"], fontName="Helvetica-Bold", textColor=BRAND,
                                spaceBefore=4)
    doc = SimpleDocTemplate(str(out_path), pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm,
                            topMargin=16 * mm, bottomMargin=16 * mm,
                            title=f"Assessment report – {horse['name']}", author=settings.business_name)

    header = Table([[Paragraph("ASSESSMENT REPORT", s["title"]),
                     Paragraph("<br/>".join(_business_lines(settings)), s["body"])]],
                   colWidths=[95 * mm, 79 * mm])
    header.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP")]))

    def box(label: str, rows: list[tuple[str, str | None]]) -> Paragraph:
        lines = [f"<b>{label}</b>"] + [f"{name}: {_esc(value)}" for name, value in rows if value]
        return Paragraph("<br/>".join(lines), s["body"])

    vet = ", ".join(v for v in (horse.get("vet_name"), horse.get("vet_practice")) if v)
    consent = horse.get("vet_consent_date")
    details = Table([[
        box("Horse", [("Name", horse["name"]), ("Breed", horse.get("breed")), ("Age", horse.get("age")),
                      ("Work", horse.get("discipline"))]),
        box("Owner", [("Name", horse.get("owner_name")), ("Phone", horse.get("owner_phone")),
                      ("Email", horse.get("owner_email")), ("Yard", horse.get("yard_address"))]),
        box("Visit", [("Date", _fmt_date(evaluation["visit_date"])), ("Vet", vet),
                      ("Vet consent", _fmt_date(consent) if consent else None)]),
    ]], colWidths=[52 * mm, 66 * mm, 56 * mm])
    details.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("BOX", (0, 0), (-1, -1), 0.5, BRAND),
        ("INNERGRID", (0, 0), (-1, -1), 0.25, colors.HexColor("#cccccc")),
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#f2f6f7")),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]))
    story = [header, Spacer(1, 6 * mm), details, Spacer(1, 4 * mm)]

    for key, heading in EVALUATION_HEADINGS:
        text = (evaluation.get(key) or "").strip()
        if not text:
            continue
        body = _text_story(text, s, subheading)
        # Keep each heading with the start of its section rather than stranding it at the foot of a page.
        story.append(KeepTogether([Paragraph(heading, s["h2"]), *body[:2]]))
        story += body[2:]

    who = _esc(settings.owner_name or settings.business_name)
    contact = settings.business_phone or settings.business_email
    consent_note = " carried out with the consent of your horse's vet" if consent else ""
    footer = (f"This report records a physiotherapy assessment{consent_note}. "
              "It is not a veterinary diagnosis. If your horse's condition changes, please contact "
              f"{who}" + (f" on {_esc(contact)}" if contact else "") + " or your vet.")
    story += [Spacer(1, 8 * mm), Paragraph(footer, s["small"]), Paragraph(_esc(settings.business_name), s["small"])]
    doc.build(story)
    return out_path
