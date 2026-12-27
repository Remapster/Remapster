# the timber hall at K-10, by hand: what stands over other floor
HALLFLOOR=HP; HALLOPEN=[[(0,0),(1,0)]]
def hw(s,h=False): out['hall'].append(f'<path id="{nid("hall-"+("hidden" if h else "ledge"))}" class="rm-s-wall_built" data-layer="{"walls-hidden" if h else "walls"}" d="M{pt(P(s))}"/>')
hw("1408,1304 1416,1304 1416,1290")
hw("1424,1280 1424,1300 1434,1300")
hw("1420,1322 1472,1322")
hw("1408,1345 1421,1345")
hw("1427,1334 1421,1334 1421,1350 1433,1350")
hw("1433,1344 1433,1366")
hw("1456,1300 1456,1322",True)
hw("1408,1304 1408,1322",True)
hw("1421,1345 1433,1345",True)
hw("1454,1334 1454,1344",True)
add('hall','floor-upper','floor-L1','rm-f-floor_built',"M1408,1304 L1416,1304 L1416,1300 L1456,1300 L1456,1322 L1408,1322 Z")
add('hall','floor-upper','floor-L1','rm-f-floor_built',"M1421,1334 L1456,1334 L1456,1344 L1433,1344 L1433,1350 L1421,1350 Z")
# landings 4 yalm under their walkway, a flight in the middle
for a,s in (('north-east-cave',"1094,1049 1117,1049"),('north-east-cave',"1127,1049 1146,1049"),('west-landing',"774,1177 797,1177"),('west-landing',"807,1177 828,1177")):
    out[a].append(f'<path id="{nid("ledge")}" class="rm-s-wall_built" data-layer="walls" d="M{pt(P(s))}"/>')
