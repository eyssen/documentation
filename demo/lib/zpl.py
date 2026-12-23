"""Draws the few ZPL commands that the label templates of the program use, as a label printer would print them."""
import re

from PIL import Image, ImageDraw, ImageFont
from reportlab.graphics.barcode.code128 import Code128

FONTS = ('/System/Library/Fonts/Supplemental/Arial Narrow Bold.ttf', '/System/Library/Fonts/Supplemental/Arial Bold.ttf')
WIDTH = 812  # 4 inches at 8 dots per millimetre


def bars(text, module, height):
    """A Code 128 barcode as an image, `module` dots for the thinnest line."""
    code = Code128(text, quiet=0)
    code.validate()
    code.encode()
    code.decompose()
    widths = [' ABCD'.index(c.upper()) if c.isalpha() else None for c in code.decomposed]
    image = Image.new('L', (sum(w * module for w in widths), height), 255)
    draw, x = ImageDraw.Draw(image), 0
    for char, width in zip(code.decomposed, widths):
        if char.isupper():  # capital letters are bars, small ones are gaps
            draw.rectangle((x, 0, x + width * module - 1, height), fill=0)
        x += width * module
    return image


def text_image(text, height, width=0):
    font = next(ImageFont.truetype(name, height) for name in FONTS)
    left, _top, right, _bottom = font.getbbox(text)
    image = Image.new('L', (max(1, right - left), round(height * 1.25)), 255)
    ImageDraw.Draw(image).text((-left, 0), text, font=font, fill=0)
    return image


def draw(code, height=330):
    """The first label of a ZPL text."""
    label = Image.new('L', (WIDTH, height), 255)
    x = y = 0
    module, size, barcode, baseline = 2, 30, None, False
    for command, arg in re.findall(r'[\^~]([A-Z][A-Z0-9@])([^^~]*)', code.split('^XZ')[0]):
        parts = arg.strip().split(',')
        if command in ('FO', 'FT'):
            x, y, baseline = int(parts[0]), int(parts[1]), command == 'FT'
        elif command == 'A0':
            size = int(parts[1])
        elif command == 'BY':
            module = int(parts[0])
        elif command == 'BC':
            barcode = (parts[0] or 'N', int(parts[1]))
        elif command == 'FD':
            text = arg.strip('\n')
            if barcode:
                turn, tall = barcode
                lines, note = bars(text, module, tall), text_image(text, 30)
                image = Image.new('L', (max(lines.width, note.width), tall + 8 + note.height), 255)
                image.paste(lines, (0, 0))
                image.paste(note, ((image.width - note.width) // 2, tall + 8))
                if turn != 'N':
                    image = image.rotate({'R': -90, 'I': 180, 'B': 90}[turn], expand=True)
                barcode = None
            else:
                image = text_image(text, size)
            label.paste(image, (x, y - size if baseline else y))
    return label.convert('RGB')
