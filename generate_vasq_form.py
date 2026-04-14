#!/usr/bin/env python3
"""
Generate Kimal VasQ Enquiry Form - CX Symposium
Interactive PDF with fillable fields for offline iPad use.
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor, white, black
from reportlab.lib.units import mm, cm
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfform
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics

# ── Kimal Brand Colours ──────────────────────────────────────────────────────
KIMAL_NAVY   = HexColor("#003366")
KIMAL_BLUE   = HexColor("#005A9C")
KIMAL_LIGHT  = HexColor("#E8F0FE")
KIMAL_MID    = HexColor("#B0C4DE")
SECTION_BG   = HexColor("#F5F8FC")
FIELD_BORDER = HexColor("#999999")
FIELD_BG     = HexColor("#FFFFFF")
TEXT_DARK     = HexColor("#1A1A1A")
TEXT_GREY     = HexColor("#555555")
REQUIRED_RED = HexColor("#CC0000")

WIDTH, HEIGHT = A4  # 595.27 x 841.89 points


def draw_header(c, y):
    """Draw the Kimal branded header bar with logo text and form title."""
    header_h = 28 * mm
    # Navy header bar
    c.setFillColor(KIMAL_NAVY)
    c.rect(0, y - header_h, WIDTH, header_h, fill=1, stroke=0)

    # KIMAL logo text
    c.setFillColor(white)
    c.setFont("Helvetica-Bold", 22)
    c.drawString(20 * mm, y - 12 * mm, "KIMAL")

    # Tagline / underline accent
    c.setStrokeColor(HexColor("#4A90D9"))
    c.setLineWidth(2)
    c.line(20 * mm, y - 14.5 * mm, 52 * mm, y - 14.5 * mm)

    # Form title
    c.setFont("Helvetica", 11)
    c.drawString(20 * mm, y - 22 * mm, "VasQ Enquiry Form – CX Symposium")

    return y - header_h


def draw_section_header(c, y, title):
    """Draw a coloured section header bar."""
    bar_h = 9 * mm
    c.setFillColor(KIMAL_BLUE)
    c.rect(15 * mm, y - bar_h, WIDTH - 30 * mm, bar_h, fill=1, stroke=0)
    c.setFillColor(white)
    c.setFont("Helvetica-Bold", 11)
    c.drawString(20 * mm, y - bar_h + 2.5 * mm, title)
    return y - bar_h - 4 * mm


def draw_label(c, x, y, number, text, required=False):
    """Draw a numbered field label. Returns y after the label."""
    c.setFillColor(TEXT_DARK)
    c.setFont("Helvetica-Bold", 9)
    label = f"{number}. {text}"
    c.drawString(x, y, label)
    if required:
        tw = c.stringWidth(label, "Helvetica-Bold", 9)
        c.setFillColor(REQUIRED_RED)
        c.setFont("Helvetica-Bold", 9)
        c.drawString(x + tw + 2, y, "*")
    return y - 4 * mm


def draw_text_field(c, x, y, name, width=None, height=8 * mm):
    """Draw a fillable text field. Returns y below the field."""
    fw = width or (WIDTH - 40 * mm)
    # Light background box
    c.setFillColor(FIELD_BG)
    c.setStrokeColor(FIELD_BORDER)
    c.setLineWidth(0.5)
    c.rect(x, y - height, fw, height, fill=1, stroke=1)
    # AcroForm text field
    c.acroForm.textfield(
        name=name,
        x=x + 1,
        y=y - height + 1,
        width=fw - 2,
        height=height - 2,
        borderWidth=0,
        borderColor=FIELD_BG,
        fillColor=FIELD_BG,
        textColor=TEXT_DARK,
        fontSize=9,
        fontName="Helvetica",
        tooltip=name.replace("_", " "),
    )
    return y - height - 5 * mm


def draw_dropdown(c, x, y, name, options, width=None, height=8 * mm):
    """Draw a text field styled as a selection field with hint text."""
    fw = width or (WIDTH - 40 * mm)
    # Show available options as hint
    hint = "  |  ".join(o for o in options if o)
    c.setFillColor(TEXT_GREY)
    c.setFont("Helvetica-Oblique", 7)
    c.drawString(x, y, f"Options: {hint}")
    y -= 3.5 * mm
    # Draw the text input field
    return draw_text_field(c, x, y, name, width=fw, height=height)


def draw_checkbox(c, x, y, name, label_text):
    """Draw a checkbox with label. Returns y below."""
    box_size = 4 * mm
    c.acroForm.checkbox(
        name=name,
        x=x,
        y=y - box_size,
        size=box_size,
        borderWidth=1,
        borderColor=FIELD_BORDER,
        fillColor=FIELD_BG,
        textColor=KIMAL_NAVY,
        tooltip=label_text,
        checked=False,
    )
    c.setFillColor(TEXT_DARK)
    c.setFont("Helvetica", 7.5)
    # Wrap long text
    max_w = WIDTH - 50 * mm
    words = label_text.split()
    lines = []
    current = ""
    for w in words:
        test = f"{current} {w}".strip()
        if c.stringWidth(test, "Helvetica", 7.5) < max_w:
            current = test
        else:
            lines.append(current)
            current = w
    if current:
        lines.append(current)

    text_x = x + box_size + 3 * mm
    ly = y - box_size + 1 * mm
    for line in lines:
        c.drawString(text_x, ly, line)
        ly -= 3.2 * mm

    total_h = max(box_size + 2 * mm, len(lines) * 3.2 * mm + 2 * mm)
    return y - total_h


def draw_radio(c, x, y, group_name, value, label_text):
    """Draw a radio button with label. Returns y below."""
    box_size = 4 * mm
    c.acroForm.radio(
        name=group_name,
        value=value,
        x=x,
        y=y - box_size,
        size=box_size,
        borderWidth=1,
        borderColor=FIELD_BORDER,
        fillColor=FIELD_BG,
        textColor=KIMAL_NAVY,
        tooltip=label_text,
        selected=False,
    )
    c.setFillColor(TEXT_DARK)
    c.setFont("Helvetica", 9)
    c.drawString(x + box_size + 3 * mm, y - box_size + 1 * mm, label_text)
    return y - box_size - 3.5 * mm


def draw_footer(c):
    """Draw a branded footer."""
    footer_h = 8 * mm
    c.setFillColor(KIMAL_NAVY)
    c.rect(0, 0, WIDTH, footer_h, fill=1, stroke=0)
    c.setFillColor(HexColor("#AABBCC"))
    c.setFont("Helvetica", 6.5)
    c.drawCentredString(
        WIDTH / 2, 2.5 * mm,
        "Kimal PLC  ·  VasQ Enquiry Form – CX Symposium  ·  Confidential"
    )


def build_pdf(filename="VasQ_Enquiry_Form_CX_Symposium.pdf"):
    c = canvas.Canvas(filename, pagesize=A4)
    c.setTitle("VasQ Enquiry Form – CX Symposium")
    c.setAuthor("Kimal PLC")
    c.setSubject("VasQ Enquiry – CX Symposium Data Collection")

    margin_x = 20 * mm

    # ── PAGE 1 ─────────────────────────────────────────────────────────────
    y = HEIGHT
    y = draw_header(c, y)
    y -= 3 * mm

    # Required note
    c.setFillColor(REQUIRED_RED)
    c.setFont("Helvetica", 7)
    c.drawString(margin_x, y, "* Required")
    y -= 3 * mm

    c.setFillColor(TEXT_GREY)
    c.setFont("Helvetica", 6.5)
    c.drawString(
        margin_x, y,
        "When you submit this form, it will not automatically collect your details like name and email address unless you provide it yourself."
    )
    y -= 6 * mm

    # ── Section 1: Data Collection ──
    y = draw_section_header(c, y, "Data Collection")
    y -= 2 * mm

    # 1. Title (dropdown)
    y = draw_label(c, margin_x, y, 1, "Title", required=False)
    y = draw_dropdown(
        c, margin_x, y, "Title",
        ["", "Mr", "Mrs", "Ms", "Miss", "Dr", "Prof", "Other"],
    )

    # 2. Full Name *
    y = draw_label(c, margin_x, y, 2, "Full Name", required=True)
    y = draw_text_field(c, margin_x, y, "Full_Name")

    # 3. Job Title and/or Department *
    y = draw_label(c, margin_x, y, 3, "Job Title and/or Department", required=True)
    y = draw_text_field(c, margin_x, y, "Job_Title_Department")

    # 4. Organisation/Hospital *
    y = draw_label(c, margin_x, y, 4, "Organisation/Hospital", required=True)
    y = draw_text_field(c, margin_x, y, "Organisation_Hospital")

    # 5. City and/or Country *
    y = draw_label(c, margin_x, y, 5, "City and/or Country", required=True)
    y = draw_text_field(c, margin_x, y, "City_Country")

    # 6. Email *
    y = draw_label(c, margin_x, y, 6, "Email", required=True)
    y = draw_text_field(c, margin_x, y, "Email")

    # 7. Phone Number
    y = draw_label(c, margin_x, y, 7, "Phone Number", required=False)
    y = draw_text_field(c, margin_x, y, "Phone_Number")

    # 8. Products You Are Interested In
    y = draw_label(c, margin_x, y, 8, "Products You Are Interested In", required=False)
    y = draw_text_field(c, margin_x, y, "Products_Interested_In", height=14 * mm)

    # 9. Notes *
    y = draw_label(c, margin_x, y, 9, "Notes", required=True)
    y = draw_text_field(c, margin_x, y, "Notes", height=14 * mm)

    draw_footer(c)
    c.showPage()

    # ── PAGE 2 ─────────────────────────────────────────────────────────────
    y = HEIGHT
    y = draw_header(c, y)
    y -= 3 * mm

    c.setFillColor(REQUIRED_RED)
    c.setFont("Helvetica", 7)
    c.drawString(margin_x, y, "* Required")
    y -= 6 * mm

    # ── Section 2: GDPR Requirements ──
    y = draw_section_header(c, y, "GDPR Requirements")
    y -= 2 * mm

    # 10. Consent
    c.setFillColor(TEXT_DARK)
    c.setFont("Helvetica-Bold", 9)
    c.drawString(margin_x, y, "10. Consent *")
    y -= 5 * mm

    c.setFont("Helvetica", 7.5)
    consent_intro = (
        "By ticking the boxes below, I consent to Kimal PLC processing my personal data to send me "
        "marketing emails for the purposes I select. I understand that:"
    )
    # Wrap the intro text
    words = consent_intro.split()
    lines = []
    current = ""
    max_w = WIDTH - 40 * mm
    for w in words:
        test = f"{current} {w}".strip()
        if c.stringWidth(test, "Helvetica", 7.5) < max_w:
            current = test
        else:
            lines.append(current)
            current = w
    if current:
        lines.append(current)
    for line in lines:
        c.drawString(margin_x, y, line)
        y -= 3.5 * mm
    y -= 2 * mm

    c.setFont("Helvetica-Oblique", 7)
    c.setFillColor(TEXT_GREY)
    c.drawString(margin_x, y, "Please select all that apply:")
    y -= 5 * mm

    # Consent checkboxes
    y = draw_checkbox(
        c, margin_x, y, "consent_voluntary",
        "My consent is voluntary."
    )
    y -= 1 * mm

    y = draw_checkbox(
        c, margin_x, y, "consent_withdraw",
        "I can withdraw my consent at any time by contacting Kimal PLC at marketing@kimal.com or by clicking the unsubscribe link in any marketing email."
    )
    y -= 1 * mm

    y = draw_checkbox(
        c, margin_x, y, "consent_lawfulness",
        "Withdrawing consent will not affect the lawfulness of processing carried out before withdrawal. Kimal PLC is the Data Controller."
    )
    y -= 1 * mm

    y = draw_checkbox(
        c, margin_x, y, "consent_gdpr",
        "We will process your personal data based on your consent under UK GDPR Article 6(1)(a)."
    )
    y -= 6 * mm

    # 11. Email preferences
    c.setFillColor(TEXT_DARK)
    c.setFont("Helvetica-Bold", 9)
    c.drawString(margin_x, y, "11. Email Preferences *")
    y -= 5 * mm

    c.setFont("Helvetica", 7.5)
    pref_intro = (
        "For information on how we use your personal data, how long we keep it, your rights, and how to lodge a "
        "complaint with the Information Commissioner's Office (ICO), please see our privacy policy. "
        "I would like to receive emails about:"
    )
    words = pref_intro.split()
    lines = []
    current = ""
    for w in words:
        test = f"{current} {w}".strip()
        if c.stringWidth(test, "Helvetica", 7.5) < max_w:
            current = test
        else:
            lines.append(current)
            current = w
    if current:
        lines.append(current)
    for line in lines:
        c.drawString(margin_x, y, line)
        y -= 3.5 * mm
    y -= 3 * mm

    y = draw_checkbox(c, margin_x, y, "pref_products", "Kimal Products")
    y -= 1 * mm
    y = draw_checkbox(c, margin_x, y, "pref_services", "Kimal Services")
    y -= 1 * mm
    y = draw_checkbox(c, margin_x, y, "pref_education", "Kimal Clinical Education")

    y -= 12 * mm

    # ── Section 3: Kimal Use Only ──
    y = draw_section_header(c, y, "Kimal Use Only")
    y -= 2 * mm

    c.setFillColor(TEXT_GREY)
    c.setFont("Helvetica-Oblique", 7.5)
    c.drawString(margin_x, y, "This section is for Kimal's use only.")
    y -= 7 * mm

    # 12. Assigned To (radio buttons)
    y = draw_label(c, margin_x, y, 12, "Assigned To", required=False)
    y -= 1 * mm
    y = draw_radio(c, margin_x, y, "Assigned_To", "JonBaker", "Jon Baker")
    y = draw_radio(c, margin_x, y, "Assigned_To", "MariaDiazAlonso", "Maria Diaz Alonso")
    y = draw_radio(c, margin_x, y, "Assigned_To", "ScottWalker", "Scott Walker")

    draw_footer(c)
    c.showPage()
    c.save()
    print(f"✓ PDF generated: {filename}")


if __name__ == "__main__":
    build_pdf()
