import re
from pathlib import Path
p=Path('out/decor.svg'); s=p.read_text()
c=[(1144,420),(1366,512),(1536,682),(1628,904)]
pts=c+[(x,2048-y) for x,y in reversed(c)]
pts+=[(2048-x,y) for x,y in reversed(pts)]
els=''.join(f'<circle id="pillar-{i}" data-layer="landmarks" class="rm-f-paper rm-s-building" cx="{x}" cy="{y}" r="22"/>\n' for i,(x,y) in enumerate(pts,1))
s=s.replace('<g id="arena" data-name="Arena">\n','<g id="arena" data-name="Arena">\n'+els)
p.write_text(s)
