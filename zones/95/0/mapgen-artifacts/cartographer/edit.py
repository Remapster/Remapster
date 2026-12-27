"""One-time edit of out/drawing.svg for 95/0 r0: the places that differ from 115/0."""
import re

p = 'out/drawing.svg'
t = open(p).read()


def sub(a, b, n=1):
    global t
    assert t.count(a) == n, (t.count(a), a[:90])
    t = t.replace(a, b)


def path(id, layer, cls, d, extra=''):
    return f'<path id="{id}" data-layer="{layer}" class="{cls}"{extra} d="{d}"/>\n'


def line(id):
    return re.search(rf'<path id="{id}" .*?/>\n', t).group(0)


def group(gid, new):
    global t
    t, n = re.subn(rf'<g id="{gid}".*?</g>\n', lambda m: new, t, flags=re.S)
    assert n == 1, gid


def edit(id, a, b):
    o = line(id)
    assert o.count(a) == 1, (id, o.count(a), a[:60])
    sub(o, o.replace(a, b))


F, W, B, T = 'rm-f-floor_field', 'rm-s-wall', 'rm-s-wall_built', 'rm-s-trail'
NW = 'M825,531 L824,534 L821,537 L818,538 L814,538 L811,537 L808,534 L807,531 L806,528 L807,525 L808,522 L811,519 L814,518 L818,518 L821,519 L824,522 L825,525 L826,528 Z'
SW = 'M755,1351 L758,1352 L761,1355 L762,1358 L762,1362 L761,1365 L758,1368 L755,1369 L752,1370 L749,1369 L746,1368 L743,1365 L742,1362 L742,1358 L743,1355 L746,1352 L749,1351 L752,1350 Z'
EA = 'M1229,1024 L1228,1030 L1223,1036 L1216,1037 L1209,1036 L1204,1030 L1203,1024 L1204,1018 L1209,1012 L1216,1011 L1223,1012 L1228,1018 Z'
ST = 'M1021,801 L1028,801 L1032,805 L1032,812 L1028,816 L1021,816 L1017,812 L1017,805 Z'

# the field's floor
sub(' M1027,795 L1027,808 L1018,808 L1018,795 Z"', f' {ST} {NW} {SW} {EA}"')
f = line('floor-1')
sub(f, f[:f.index('M761,955')] + 'M754,925 L774,925 ' + f[f.index('L774,922'):])
edit('floor-1', 'L754,924 L759,934 L759,945 L762,950 Z', 'Z')
f = line('floor-1')
sub(f, f[:f.index('L1335,487 ')] + 'L1328,487 L1328,473 ' + f[f.index('L1326,474'):])
f = line('floor-1')
sub(f, f[:f.index('L1403,939 ')] + 'L1404,939 L1404,921 ' + f[f.index('L1393,919'):])
edit('floor-1', 'L1144,1323 L1144,1300', 'L1144,1323 L1144,1316 L1153,1316 L1153,1307 L1144,1307 L1144,1300')
edit('floor-1', 'L1100,606 L1089,600', 'L1100,606 L1100,603 L1091,601 L1089,600')

# south-west closing
o = line('wall-1')
sub(o, o[:o.index('L754,924')] + 'L754,925"/>\n' + path('wall-68', 'walls', B, 'M754,925 L774,925'))
o = line('wall-2')
sub(o, o[:o.index('M727,1006')] + 'M774,925 ' + o[o.index('L774,922'):])

# north-east and east closings, and the mouth of the new tunnel
o = line('wall-7')
body = o[o.index('L1326,474'):o.index('L1089,600')]
rest = o[o.index('L1089,600'):].split('"')[0]
sub(o, path('wall-7', 'walls', W, 'M1328,473 ' + body + 'L1100,603')
    + path('wall-69', 'walls', W, 'M1091,601 ' + rest)
    + path('wall-70', 'walls', B, 'M1328,473 L1328,487')
    + path('wall-71', 'walls', B, 'M1404,921 L1404,939'))
o = line('wall-11')
sub(o, o[:o.index('M1427,941')] + 'M1404,921 ' + o[o.index('L1393,919'):o.index('L1335,487')] + 'L1328,487"/>\n')
o = line('wall-10')
sub(o, o[:o.index('L1403,939')] + 'L1404,939"/>\n')

# the closed gate to Port Windurst
edit('wall-12', 'L1144,1315', 'L1144,1316')
edit('wall-15', 'M1144,1308', 'M1144,1307')
o = line('wall-15')
sub(o, o + path('wall-72', 'walls', B, 'M1144,1307 L1153,1307 L1153,1316 L1144,1316'))

for g in ('exit-east-sarutabaruta-south', 'exit-east-sarutabaruta-north', 'exit-giddeus', 'exit-port-windurst'):
    group(g, '')
sub('data-name="Exit to Windurst Waters"', 'data-name="Exit to Windurst Waters [S]"')

# solid towers
group('outpost', '<g id="stone-tower" data-name="Stone Tower">\n' + path('wall-44', 'walls', B, ST) + '</g>\n')
for g, n, w, r in (('northwest-tower', 'Northwest', 'wall-48', NW), ('southwest-tower', 'Southwest', 'wall-51', SW),
                   ('east-tower', 'East', 'wall-54', EA)):
    group(g, f'<g id="{g}" data-name="{n} Horutoto Tower">\n' + path(w, 'walls', B, r) + '</g>\n')

# the west cave with a closed end, and the new way north
group('exit-balgas-dais', '<g id="west-cave" data-name="West Cave">\n'
      + path('floor-8', 'floor-L0', 'rm-f-paper', 'M826,1199 L834,1199 L841,1201 L848,1198 L857,1197 L856,1204 L851,1204 L842,1208 L834,1205 L826,1205 Z')
      + path('wall-73', 'walls', T, 'M857,1197 L848,1198 L841,1201 L834,1199 L826,1199 L826,1205 L834,1205 L842,1208 L851,1204 L856,1204')
      + '</g>\n<g id="fort-way" data-name="Way to Fort Karugo-Narugo [S]">\n'
      + path('floor-15', 'floor-L0', 'rm-f-paper', 'M1091,601 L1097,600 L1098,592 L1103,588 L1108,584 L1116,584 L1115,592 L1112,595 L1102,596 L1100,603 Z')
      + path('wall-74', 'walls', T, 'M1091,601 L1097,600 L1098,592 L1103,588 L1108,584')
      + path('wall-75', 'walls', T, 'M1100,603 L1102,596 L1112,595 L1115,592 L1116,584')
      + path('floor-16', 'floor-L0', F, 'M1108,584 L1108,577 L1111,571 L1116,571 L1116,562 L1111,562 L1113,556 L1109,546 L1113,537 L1127,537 L1128,543 L1128,562 L1124,562 L1124,571 L1129,571 L1131,577 L1125,583 L1116,584 Z')
      + path('wall-76', 'walls', W, 'M1108,584 L1108,577 L1111,571')
      + path('wall-77', 'walls', B, 'M1111,571 L1116,571 L1116,562 L1111,562')
      + path('wall-78', 'walls', W, 'M1111,562 L1113,556 L1109,546 L1113,537')
      + path('wall-79', 'walls', W, 'M1116,584 L1125,583 L1131,577 L1129,571')
      + path('wall-80', 'walls', B, 'M1129,571 L1124,571 L1124,562 L1128,562')
      + path('wall-81', 'walls', W, 'M1128,562 L1128,543 L1127,537')
      + '</g>\n<g id="exit-fort-karugo-narugo" data-name="Exit to Fort Karugo-Narugo [S]">\n'
      + path('floor-17', 'context', F, 'M1113,537 L1113,528 L1111,520 L1113,512 L1116,504 L1127,504 L1127,520 L1126,529 L1127,537 Z', ' data-covered="no"')
      + '</g>\n')
open(p, 'w').write(t)
