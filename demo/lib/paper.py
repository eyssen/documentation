"""Small PDF files for the pages about documents: a title, some text and form fields."""
import base64
import io
import os

from reportlab.lib.colors import HexColor, white
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

FONTS = '/System/Library/Fonts/Supplemental'  # has all letters of our languages, unlike the web fonts of Odoo


def make_pdf(title, lines, fields=()):
    """`fields` are (label, form field name) pairs below the text. Returns base64."""
    for name, file in (('Text', 'Arial.ttf'), ('Title', 'Arial Bold.ttf')):
        pdfmetrics.registerFont(TTFont(name, os.path.join(FONTS, file)))
    data = io.BytesIO()
    page = canvas.Canvas(data, pagesize=A4, invariant=1)
    width, height = A4
    page.setFillColor(HexColor('#0b3d7a'))
    page.rect(0, height - 190, width, 190, stroke=0, fill=1)
    page.setFillColor(white)
    page.setFont('Title', 30)
    page.drawString(56, height - 120, title)
    y = height - 250
    page.setFillColor(HexColor('#22252b'))
    page.setFont('Text', 13)
    for line in lines:
        page.drawString(56, y, line)
        y -= 24
    y -= 16
    for label, name in fields:
        page.setFont('Title', 12)
        page.drawString(56, y + 6, label)
        page.acroForm.textfield(name=name, x=220, y=y, width=300, height=22, fontSize=12, borderWidth=0,
                                fillColor=HexColor('#eef2f7'), textColor=HexColor('#22252b'), forceBorder=False)
        y -= 38
    page.showPage()
    page.save()
    return base64.b64encode(data.getvalue()).decode()
