"""Trees: conifer -> tree-bare-3, foot unchanged. Climbs: eight rm-two-way, from the remark climbs-two-way-arrows."""
import re
P = 'out/decor.svg'
s = open(P).read()
W, H, AX, AY = 36, 85, 19.3, 83


def tree(m):
    n, x, w, mir = int(m[1]), float(m[2]), float(m[4]), m[6] or ''
    y, k = float(m[3]), float(m[4]) / 32
    fx, fy = round(x + 16 * k), round(y + 54 * k)
    k = [1.05, .97, .93, 1.0, .95, 1.07][n % 6]
    tr = f' transform="translate({2 * fx} 0) scale(-1 1)"' if mir else ''
    return (f'<use id="tree-{n}" data-layer="decorations" href="#rm-tree-bare-3" x="{fx - AX * k:.1f}" '
            f'y="{fy - AY * k:.1f}" width="{W * k:.1f}" height="{H * k:.1f}"{tr}/>')


s, c = re.subn(r'<use id="conifer-(\d+)" data-layer="decorations" href="#rm-conifer" x="([\d.]+)" y="([\d.]+)" '
               r'width="([\d.]+)" height="([\d.]+)"( transform="[^"]*")?/>', tree, s)
assert c == 34, c
K = .65
climbs = [('g6', 912, 789, 1), ('h6', 976, 821, 1), ('g7-pond', 944, 884, 1), ('f7', 811, 908, 0),
          ('g7', 841, 940, 0), ('g8', 871, 972, 0), ('i11', 1160, 1388, 0), ('i10', 1190, 1340, 0)]
out = []
for n, x, y, up in climbs:
    tr = f' transform="rotate(90 {x} {y})"' if up else ''
    out.append(f'<use id="climb.{n}" data-layer="decorations" href="#rm-two-way" x="{x - 56 * K:.1f}" '
               f'y="{y - 20 * K:.1f}" width="{112 * K:.1f}" height="{40 * K:.1f}"{tr}/>')
g = '<g id="terraces" data-name="Terraces">\n'
assert g in s and 'climb.' not in s
open(P, 'w').write(s.replace(g, g + '\n'.join(out) + '\n'))
