"""Draws the marks on the finished pictures. The only place that decides how a mark looks.

The clean pictures and the positions of the marks are kept in $DEMO_DATA/clean, so after a change
here `demo/run.sh marks` redraws every picture without taking it again.
"""
from PIL import Image, ImageDraw, ImageFont

COLOR = (240, 90, 10)
SCALE = 2      # pictures are taken at double resolution
WIDTH = 3      # line width, gap and radius in screen pixels
GAP = 4
RADIUS = 7
BADGE = 11     # radius of the number


def draw(picture, marks, numbered=False):
    """Frames, for one point of the text; numbered frames when the text goes through several steps."""
    if not marks:
        return picture
    # Drawn at four times the size and scaled down, which gives smooth curves.
    zoom = 4
    layer = Image.new('L', (picture.width * zoom, picture.height * zoom), 0)
    pen = ImageDraw.Draw(layer)
    frames = []
    for m in marks:
        box = [max(0, (m['x'] - GAP) * SCALE), max(0, (m['y'] - GAP) * SCALE),
               min(picture.width - 1, (m['r'] + GAP) * SCALE), min(picture.height - 1, (m['b'] + GAP) * SCALE)]
        if box[2] <= box[0] or box[3] <= box[1]:
            raise ValueError(f'The marked place is outside the picture: {m}')
        frames.append(box)
        pen.rounded_rectangle([v * zoom for v in box], RADIUS * SCALE * zoom, outline=255, width=WIDTH * SCALE * zoom)
    badges = [badge_place(picture, box) for box in frames] if numbered else []
    size = BADGE * SCALE
    for cx, cy in badges:
        pen.ellipse([(cx - size) * zoom, (cy - size) * zoom, (cx + size) * zoom, (cy + size) * zoom], fill=255)
    result = picture.copy()
    result.paste(COLOR, mask=layer.resize(picture.size, Image.LANCZOS))
    pen = ImageDraw.Draw(result)
    font = ImageFont.load_default(size=14 * SCALE)
    for number, place in enumerate(badges, 1):
        pen.text(place, str(number), fill='white', font=font, anchor='mm')
    return result


def badge_place(picture, box):
    """The first place on or beside the frame where the number covers nothing but plain background."""
    size = BADGE * SCALE
    left, top, right, bottom = box
    middle = (top + bottom) / 2
    places = [(left, top), (right, top), (left, bottom), (right, bottom),
              (left - size, middle), (right + size, middle), (left, middle), (right, middle)]
    grey = picture.convert('L')

    def unrest(place):
        x, y = place
        area = (round(x - size), round(y - size), round(x + size), round(y + size))
        if area[0] < 0 or area[1] < 0 or area[2] > picture.width or area[3] > picture.height:
            return 1000
        low, high = grey.crop(area).getextrema()
        return high - low

    found = min(places, key=lambda place: (unrest(place) > 25 and unrest(place), places.index(place)))
    return (min(max(found[0], size), picture.width - size), min(max(found[1], size), picture.height - size))
