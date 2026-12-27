"""The ramp's treads: lines between the two walls of the way, fanned in both bends."""
import math
import subprocess
import sys

OUT = [(1005, 818), (1003, 794), (1004, 780), (1014, 767), (1028, 753), (1038, 749), (1134, 749),
       (1145, 754), (1169, 773), (1174, 790), (1171, 818)]
INN = [(1043, 818), (1049, 793), (1073, 787), (1101, 787), (1127, 793), (1133, 818)]


def part(path, start, end, i, j):
    """The path from start over its points i..j-1 to end."""
    return [start, *path[i:j], end]


def at(path, t):
    d = [math.dist(a, b) for a, b in zip(path, path[1:])]
    want = t * sum(d)
    for a, b, n in zip(path, path[1:], d):
        if want <= n + 1e-9:
            return tuple(p + (q - p) * want / n for p, q in zip(a, b))
        want -= n
    return path[-1]


def fan(outer, inner, n):
    return [(at(outer, k / n), at(inner, k / n)) for k in range(n + 1)]


lines = [((1008, 829), (1040, 829)), ((1006, 824), (1042, 824)), ((1005, 818), (1043, 818))]
lines += fan(part(OUT, (1004.5, 812), (1073, 749), 1, 6), part(INN, (1044.4, 812), (1073, 787), 1, 2), 14)
lines += [((x, 749), (x, 787)) for x in (1078.5, 1084, 1090, 1095.5)]
lines += fan(part(OUT, (1101, 749), (1171.6, 812), 6, 10), part(INN, (1101, 787), (1131.6, 812), 4, 5), 14)
lines += [((1171, 818), (1133, 818)), ((1171, 824), (1133, 824)), ((1171, 829), (1133, 829))]

svg = ""
for k, ((a, b), (c, d)) in enumerate(lines, 1):
    svg += (f'<path id="stair-{k}" data-layer="stairs" class="rm-s-stair" '
            f'd="M{round(a)},{round(b)} L{round(c)},{round(d)}"/>')
print(len(lines), "treads")
sys.exit(subprocess.run([sys.executable, "svgq.py", "add", "ramp", svg]).returncode)
