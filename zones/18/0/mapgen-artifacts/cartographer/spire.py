import re
p = 'out/drawing.svg'
s = open(p).read()
m = re.search(r'<path id="floor-6" [^>]*? d="([^"]+)"/>\n', s)
pts = m.group(1).replace('M', '').replace(' Z', '').split(' L')
assert pts[0] == '1100,996' and pts[-1] == '1076,996'
back = pts[::-1]  # down the west side, round the south end, up the east side
wall = f'<path id="wall-25" data-layer="walls" class="rm-s-wall" d="M{" L".join(back)}"/>\n'
s = s.replace(m.group(0), wall)
f = re.search(r'<path id="floor-5" [^>]*? d="M1100,996 [^"]*?L1076,996( Z)', s)
s = s[:f.start(1)] + ''.join(' L' + q for q in back[1:-1]) + s[f.start(1):]
assert 'floor-6' not in s and 'data-layer="context"' not in s
open(p, 'w').write(s)
