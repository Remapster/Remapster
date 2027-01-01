import json
p='out/handoff.json';h=json.load(open(p))
for e in h:
    if e['id'].startswith('sand-pit-'):
        e['text']="A steep funnel in the sand, 6 to 8 yalms deep, closed on purpose: a pit (W-12). The data has no walkable floor in it, and unseen walls along most of its rim keep people out. It gets no red arrow. The game map does not show it."
    if e['id']=='court-debris':
        e['text']="Fallen stones lie at the east end of the middle court, box 1040 1064 1052 1080. The ramp there ends on a fallen stone platform, closed by ledge-8; see middle-court-east-drop."
    if e['id']=='mouths-widened':
        e['text']=e['text'].replace("The gates of the sunken courts are 8 px wide for the same reason; in the data they are about 3 px.","The gates of the sunken courts are 8 px wide for the same reason; in the data they are about 3 px. The two gates of the middle court have a ledge across.")
def add(i,to,box,text,**k):h.append({"id":i,"for":to,"applies_to":{"box":box},"text":text,**k})
add("middle-court-east-drop",["decorator","reviewer"],[1040,1064,1054,1080],"ledge-8 closes the east end of the middle court on purpose, though the game map draws it open: people drop from the stone platform 1.6 to 1.9 yalms to the desert and cannot get back up. It needs one small red arrow (E-09, F009) across the ledge at 1052,1073, pointing east, its head on the desert and clear of the dashed tunnel at x 1069.")
add("middle-court-gate-drops",["decorator","reviewer"],[968,1032,1030,1092],"ledge-9 and ledge-10 lie across the two mouths of the middle court on purpose: the steps below each landing are broken off, so people who come out of the tunnels drop about 3 yalms into the court and cannot get back. Each needs a small red arrow, or the mouth reads as walled up. At 1013,1040 it points west, its tail in the dashed tunnel; at 976,1076 it points north, its tail in the tunnel. The court is 10 px wide, 7 px between its lines, so keep the heads short. The landings are only about 3 px deep, so the lines stand at the mouths and not at the landings' edges (W-05, tunnel ending in a drop).")
add("middle-court-one-way",["reviewer"],[968,1032,1054,1080],"The middle court is closed all round on purpose. By the data people only come out here, from Quicksand Caves and the Cloister of Tremors, and leave over the east ledge.",meant=True)
json.dump(h,open(p,'w'),indent=1,ensure_ascii=False)
r=[{"id":"F007","reply":"fixed","text":"ledge-8 now joins the ends of wall-41 and wall-40 round the stone platform: 1040,1067 - 1046,1066 - 1050,1068 - 1052,1071 - 1052,1076 - 1049,1078 - 1044,1078 - 1040,1076. The 3D views from the east and south show the platform's edge over the sand. Its south side rests on the unseen wall alone, as you say. floor-1 already ran under it, so it is unchanged there. The handoff middle-court-east-drop names the edge for the arrow.","changed":["ledge-8"]},
{"id":"F010","reply":"fixed","text":"ledge-1 to ledge-5 have data-pit in place of data-hole, with the same outlines, and the preview fills them brown. floor-1 had no holes under them; it has them now, as W-11 and W-12 ask. The five handoffs are corrected.","changed":["ledge-1","ledge-2","ledge-3","ledge-4","ledge-5","floor-1"]},
{"id":"F008","reply":"fixed","text":"I looked at both stairs from the court. The upper steps end in the air: by the height map at the middle gate the lowest is at about -3.8, some 1.4 yalms over the sand at -5.2, more than the 1 yalm people can climb. Each drop now has its ledge, but across the tunnel's mouth and not along the landing: a landing is only about 3 px deep, and a second 3 px line there would run into the wall. W-05 puts the line across where a tunnel ends in a drop. ledge-9 is at 1013,1036 to 1013,1044, ledge-10 at 972,1076 to 980,1076. Each needs its red arrow, or the mouth looks walled up; there is room with the tail in the tunnel. See the handoff middle-court-gate-drops.","changed":["ledge-9","ledge-10"]}]
json.dump(r,open('out/replies.json','w'),indent=1)
open('out/report.md','w').write('''# Eastern Altepa Desert, 114/0, regeneration, round r0

## This round
- F007: the east end of the middle court is closed by a ledge round the fallen stone platform (ledge-8). People can drop out there, not get in.
- F008: a ledge across each of the two tunnel mouths of that court (ledge-9, ledge-10). The steps below them are broken off.
- F010: the five sand pits are marked as pits, and floor-1 has a hole under each.
- The ticket (F006): the leader in H-8 and the north arrow in I-5 are not in my files. I changed nothing for them.
- The rest of the drawing is unchanged. There are no remarks.

## Moved or left out on purpose
- The ledges at the tunnel mouths stand about 3 px from the real edge of the landings, which are too small to draw.
- Ground outside the cliffs is left out, though the data counts it as walkable: the data gives no way there, and the game map ends at the cliffs.
- Three tunnels are shifted by up to about 10 px, so that their dashes do not lie on a cliff line. The three natural mouths and the court gates are wider than in the data.
- The closed stub south of the middle court, the pond's edge, the tent and the boulders are not drawn. The last three are for the decorator.

## Checks
- `svgq reach`: the middle court, exit z366 and the west tunnel's end are reported as cut off; each has a handoff that says why.
- `svgq lint` lists 25 loose ends: cliffs that run on outside, open ends of the other courts, and one side of the north tunnel.
- `measure drops` still lists many drops. I read only the tallest this round; they lie at the tunnels past the exits, under the cliffs.

## Unsure
- The three new ledges rest on the data's unseen walls and drops and on the 3D views. Nobody has tried them in the game. If people can get into the middle court, all three are wrong.
- Until the decorator sets the red arrows, the two tunnel mouths look walled up.
- Whether the five pits should show: the game map leaves them out.
- The floor in the courts is drawn as natural ground because sand covers it; it could also be laid floor.
''')
