"""platform-stencil: swap the five hand-drawn platforms for the stencil, 20 px square."""
import re
from pathlib import Path

svg = Path(__file__).resolve().parent.parent / "out" / "decor.svg"
text = svg.read_text()
SIZE = 20
for name, x, y in (("north", 1024, 992), ("west", 960, 1056), ("east", 1088, 1056),
                   ("arena-west", 982, 1162), ("arena-east", 1066, 1162)):
    use = (f'<use id="teleporter-{name}" data-layer="decorations" href="#rm-teleporter-aht-urhgan" '
           f'x="{x - SIZE // 2}" y="{y - SIZE // 2}" width="{SIZE}" height="{SIZE}"/>\n')
    text, n = re.subn(rf'<path id="platform-{name}" [^>]*/>\n<circle id="platform-{name}-disc" [^>]*/>\n',
                      use, text)
    assert n == 1, name
svg.write_text(text)
