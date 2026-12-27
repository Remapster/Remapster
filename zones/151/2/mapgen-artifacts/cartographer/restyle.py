"""r0 of 2026-12-27: bring out/drawing.svg to the style guide. Run from the sandbox."""
import re

P = "out/drawing.svg"
s = open(P, encoding="utf-8").read()


def swap(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:60])
    s = s.replace(old, new)


# the embedded styles: today's values
swap(".rm-s-wall{fill:none;stroke:#432206;stroke-width:4;", ".rm-s-wall{fill:none;stroke:#432206;stroke-width:3;")
swap(".rm-f-floor_field{fill:#f0d396}", ".rm-f-floor_field{fill:#eac883}")

d = dict(re.findall(r'<path id="([^"]+)"[^>]* d="([^"]+)"', s))


def pts(i):
    return re.findall(r"\d+,\d+", d[i])


def line(p):
    return "M" + " L".join(p) + " Z"


def floor(i, cls, p):
    return '<path id="%s" class="%s" data-layer="floor-L0" d="%s"/>\n' % (i, cls, line(p))


def run(*parts):
    out = []
    for p in parts:
        for q in p:
            if not out or out[-1] != q:
                out.append(q)
    return out


r = lambda i: pts(i)[::-1]
B = "rm-f-floor_built"
north_hole, south_hole = pts("ledge-te9bf9"), pts("ledge-ta99fa")

# the ring: natural ground, with the two holes out of it
ring = run(r("wall-t9c811"), r("wall-td0286"), r("wall-t8b974"), r("wall-t43c55")[:0], ["1062,1081"],
           r("wall-t43c55"), r("wall-t0f16f"), r("wall-t125d0"), r("wall-tda7f2"))
old = re.search(r'<path id="floor-1".*?/>\n', s).group(0)
swap(old, '<path id="floor-1" class="rm-f-floor_field" data-layer="floor-L0" fill-rule="evenodd" d="%s %s %s"/>\n'
     % (line(ring), line(south_hole), line(north_hole)))

# the corridors and halls: laid floor, a piece for each part
east = run(["986,782"], pts("wall-t1feae")[2:], pts("wall-t0053a"), pts("wall-t6f01a")[:0],
           pts("wall-t1457c"), pts("wall-t1cc68"), pts("wall-t6f01a"), pts("wall-t1fad7"),
           ["1130,1235", "1130,1261"], r("wall-t2f133")[2:], r("wall-td142b"),
           r("wall-t6a364"), r("wall-t35366"), r("wall-tce2cb"), r("wall-t3dcdf"))
nw = run(pts("wall-tc266a"), r("wall-t85480"))
west = run(pts("wall-t15c1d"), pts("wall-tca2eb"))


def into(group, text):
    global s
    m = re.search(r'<g id="%s"[^>]*>\n' % group, s)
    s = s[:m.end()] + text + s[m.end():]


into("north-passage", floor("floor-7", B, east))
into("northwest-hall", floor("floor-8", B, nw))
into("west-passage", floor("floor-9", B, west))
into("idol-room", floor("floor-10", B, pts("wall-t89486")))
into("ring-room", floor("floor-11", B, run(pts("wall-t30efd"), pts("wall-t82069"))))

# holes (W-11)
for i in ("ledge-ta99fa", "ledge-te9bf9"):
    swap('<path id="%s" class="rm-s-wall"' % i, '<path id="%s" data-hole="1" class="rm-s-wall"' % i)

# the ways past the passages: 36 px (E-02, E-03)
swap("M896,858 L896,870 L884,870 L884,858 Z", "M896,858 L896,870 L860,870 L860,858 Z")
swap("M832,1114 L832,1126 L846,1126 L846,1114 Z", "M832,1114 L832,1126 L868,1126 L868,1114 Z")
swap("M1280,986 L1280,998 L1266,998 L1266,986 Z", "M1280,986 L1280,998 L1244,998 L1244,986 Z")
swap("M1152,1178 L1152,1190 L1166,1190 L1166,1178 Z", "M1152,1178 L1152,1190 L1188,1190 L1188,1178 Z")

# the stone door: its true width, 4 yalm (R-06, R-07)
swap("M1085,1235 L1085,1242", "M1085,1235 L1085,1243")
swap("M1085,1254 L1085,1261", "M1085,1253 L1085,1261")

open(P, "w", encoding="utf-8", newline="\n").write(s)
