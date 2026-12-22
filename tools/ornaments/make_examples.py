"""Cut the example crops in assets/examples/ornaments/ from the hand-drawn maps.

Run from the repo root: python3 -I tools/ornaments/make_examples.py
Boxes are (x, y, w, h) in the 2048 px art; each crop is scaled to at most MAX_W px wide and saved as JPEG.
"""
import os

from PIL import Image

OUT = 'assets/examples/ornaments'
MAX_W = 320
CROPS = {
    # map furniture
    'banner-plain': ('230', (120, 120, 1000, 180)),
    'banner-subtitle': ('151_1', (520, 190, 1240, 260)),
    'floor-stack': ('151_1', (1520, 270, 140, 140)),
    'compass': ('151_1', (1500, 1460, 460, 500)),
    'grid-corner-torn': ('151_1', (0, 0, 300, 300)),
    'grid-corner-clean': ('230', (0, 0, 300, 300)),
    'parchment-default': ('151_1', (300, 1300, 120, 120)),
    'parchment-shadowreign': ('80', (300, 1300, 120, 120)),
    'parchment-abyssea': ('15', (300, 1000, 120, 120)),
    'parchment-escha': ('288', (300, 1300, 120, 120)),
    'parchment-dynamis': ('185', (300, 1300, 120, 120)),
    'parchment-woe': ('182_1', (300, 1300, 120, 120)),
    'nation-header': ('100', (1430, 220, 520, 460)),
    'legend-box': ('149', (160, 420, 420, 180)),
    'backdrop-art': ('182_1', (0, 0, 2048, 2048)),
    'context-ghost': ('157_1', (483, 515, 1080, 1040)),
    'context-ghost-unreachable': ('259_1', (1150, 400, 850, 1000)),
    # per-map annotations
    'exit-label': ('151_1', (250, 950, 480, 160)),
    'exit-label-city-field': ('230', (580, 1250, 225, 215)),
    'exit-label-residential': ('230', (1600, 335, 315, 210)),
    'exit-label-sublabel': ('261', (750, 1635, 245, 140)),
    'exit-label-tower-sublabel': ('116', (459, 290, 522, 155)),
    'exit-label-leader': ('50', (540, 1380, 460, 460)),
    'callout-sea-route': ('4_1', (1060, 953, 812, 203)),
    'callout-password': ('151_1', (1020, 1060, 500, 120)),
    'callout-lever': ('151_2', (1130, 1200, 580, 260)),
    'door-label': ('176_1', (760, 1300, 280, 200)),
    'door-label-named-entity': ('200_2', (515, 673, 491, 289)),
    'floor-link-ramp': ('26_1', (620, 740, 420, 140)),
    'floor-link-elevator': ('143_1', (980, 910, 520, 200)),
    'building-callout': ('230', (930, 365, 515, 630)),
    'street-name': ('230', (1530, 770, 290, 80)),
    'street-name-rotated': ('50', (500, 940, 80, 300)),
    'region-name': ('103', (120, 840, 190, 120)),
    'outpost-callout': ('100', (480, 1120, 450, 160)),
    'sea-name': ('103', (480, 1480, 600, 230)),
    'river-name': ('116', (1432, 740, 330, 80)),
    'mountain-name': ('123', (1218, 417, 470, 353)),
    'one-way-arrows': ('149', (640, 900, 520, 300)),
    'landmark-pictogram': ('51', (278, 560, 512, 160)),
    'terrain-stamps': ('100', (803, 577, 260, 170)),
    'handwritten-note': ('151_4', (1325, 513, 600, 855)),
}


def main():
    os.makedirs(OUT, exist_ok=True)
    for name, (m, (x, y, w, h)) in CROPS.items():
        im = Image.open(f'addons/remapster/img/maps/{m}.png').convert('RGB').crop((x, y, x + w, y + h))
        if im.width > MAX_W:
            im = im.resize((MAX_W, round(im.height * MAX_W / im.width)), Image.LANCZOS)
        im.save(os.path.join(OUT, f'{name}.jpg'), quality=65, optimize=True)


if __name__ == '__main__':
    main()
