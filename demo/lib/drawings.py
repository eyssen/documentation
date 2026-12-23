"""Simple own product pictures, so that no foreign photo gets into the documentation."""
import base64
import io

from PIL import Image, ImageDraw, ImageFont

WOOD, DARK, STEEL, BLUE, LIGHT = '#c8925a', '#8a5e34', '#5c6670', '#2f5f9e', '#e9edf2'
# shape name -> list of (kind, box or points in a 100 x 100 grid, colour)
SHAPES = {
    'shirt': [('poly', [30, 22, 44, 18, 56, 18, 70, 22, 90, 42, 78, 52, 71, 45, 71, 86, 29, 86, 29, 45, 22, 52, 10, 42], '#5b7fa6'),
              ('poly', [44, 18, 56, 18, 50, 30], '#e8edf3'), ('line', [50, 30, 50, 86], '#46658a')],
    'tin': [('box', [22, 38, 78, 78], '#c9973f'), ('box', [20, 28, 80, 40], '#4a4f57'), ('box', [32, 48, 68, 68], '#f7f1e4')],
    'desk': [('box', (10, 36, 90, 44), WOOD), ('box', (14, 44, 19, 84), DARK), ('box', (81, 44, 86, 84), DARK),
             ('box', (56, 44, 81, 58), DARK), ('box', (66, 50, 71, 52), LIGHT)],
    'chair': [('round', (32, 12, 68, 46), BLUE), ('box', (47, 44, 53, 54), STEEL), ('round', (26, 52, 74, 62), BLUE),
              ('line', (34, 62, 26, 88), STEEL), ('line', (66, 62, 74, 88), STEEL)],
    'lamp': [('box', (30, 82, 66, 88), STEEL), ('line', (46, 82, 34, 50), STEEL), ('line', (34, 50, 58, 28), STEEL),
             ('poly', (50, 20, 66, 34, 82, 44, 58, 52, 46, 34), BLUE)],
    'drawer': [('round', (28, 18, 72, 84), WOOD), ('box', (32, 24, 68, 40), DARK), ('box', (32, 43, 68, 59), DARK),
               ('box', (32, 62, 68, 78), DARK), ('box', (45, 31, 55, 33), LIGHT), ('box', (45, 50, 55, 52), LIGHT),
               ('box', (45, 69, 55, 71), LIGHT)],
    'shelf': [('box', (24, 10, 76, 90), DARK), ('box', (28, 14, 72, 86), LIGHT), ('box', (28, 36, 72, 40), DARK),
              ('box', (28, 61, 72, 65), DARK), ('box', (32, 18, 37, 36), BLUE), ('box', (38, 21, 43, 36), WOOD),
              ('box', (58, 45, 63, 61), BLUE), ('box', (64, 42, 69, 61), STEEL), ('box', (32, 70, 46, 86), WOOD)],
    'cablebox': [('round', (14, 40, 86, 74), LIGHT), ('box', (14, 48, 86, 52), STEEL), ('round', (40, 58, 60, 66), STEEL),
                 ('line', (86, 62, 97, 80), STEEL)],
    'pattern': [('box', (0, 0, 12, 100), BLUE), ('box', (25, 0, 37, 100), BLUE),
                ('box', (50, 0, 62, 100), BLUE), ('box', (75, 0, 87, 100), BLUE),
                ('box', (0, 0, 100, 12), STEEL), ('box', (0, 25, 100, 37), STEEL),
                ('box', (0, 50, 100, 62), STEEL), ('box', (0, 75, 100, 87), STEEL)],
    'stool': [('round', (26, 26, 74, 38), BLUE), ('box', (47, 38, 53, 70), STEEL), ('line', (50, 70, 26, 86), STEEL),
              ('line', (50, 70, 74, 86), STEEL), ('line', (50, 70, 50, 90), STEEL)],
}


def product_image(shape):
    size, zoom = 512, 2
    unit = size * zoom / 100
    image = Image.new('RGB', (size * zoom, size * zoom), 'white')
    pen = ImageDraw.Draw(image)
    for kind, points, color in SHAPES[shape]:
        points = [p * unit for p in points]
        if kind == 'box':
            pen.rectangle(points, fill=color)
        elif kind == 'round':
            pen.rounded_rectangle(points, 4 * unit, fill=color)
        elif kind == 'line':
            pen.line(points, fill=color, width=round(4 * unit))
        else:
            pen.polygon(points, fill=color)
    data = io.BytesIO()
    image.resize((size, size), Image.LANCZOS).save(data, 'PNG')
    return base64.b64encode(data.getvalue())


def wordmark(text, color=BLUE):
    """A plain brand logo: a coloured tile with the initial and the name next to it."""
    font = ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf', 120)
    width = int(font.getlength(text))
    image = Image.new('RGB', (width + 260, 220), 'white')
    pen = ImageDraw.Draw(image)
    pen.rounded_rectangle((20, 20, 200, 200), 36, fill=color)
    pen.text((110, 110), text[0], font=font, fill='white', anchor='mm')
    pen.text((230, 110), text, font=font, fill=STEEL, anchor='lm')
    data = io.BytesIO()
    image.save(data, 'PNG')
    return base64.b64encode(data.getvalue())
