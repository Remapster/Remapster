s=open('scratch/build.py').read()
a=s.index("            n=max(1,math.ceil"); b=s.index("            cur=(x,y)\n")
s=s[:a]+"""            cx,cy=round(cx),round(cy); q4=math.pi/(4 if r>20 else 2); g=math.radians(9)
            lo,hi=min(t0,t0+dt),max(t0,t0+dt)
            br=[j*q4 for j in range(-20,21) if lo+g<j*q4<hi-g]
            if dt<0: br.reverse()
            ts=[t0]+br+[t0+dt]; p=(x0,y0)
            for i in range(1,len(ts)):
                a0,a1=ts[i-1],ts[i]; k=4/3*math.tan((a1-a0)/4)*r
                e=(x,y) if i==len(ts)-1 else (round(cx+r*math.cos(a1)),round(cy+r*math.sin(a1)))
                c1=(p[0]-k*math.sin(a0),p[1]+k*math.cos(a0)); c2=(e[0]+k*math.sin(a1),e[1]-k*math.cos(a1))
                out.append('C'+' '.join(f'{round(u)},{round(w)}' for u,w in (c1,c2,e))); p=e
"""+s[b:]
s=s.replace("A16 16 0 1 0 819,825 L","C827,816 827,814 827,811 C827,802 820,795 811,795 C802,795 795,802 795,811 C795,820 802,827 811,827 C814,827 816,827 819,825 L")
open('scratch/build.py','w').write(s)
import json
B=lambda *b:{"box":list(b)}
three=[("ne",[1161,777,1271,887]),("se",[1161,1161,1271,1271]),("sw",[777,1161,887,1271])]
H=[]
for k,b in three:
    H.append({"id":"spiral-"+k,"for":["decorator","reviewer"],"meant":True,"applies_to":{"box":b},"text":
     "Spiral stairs down to 157/8. The flight goes down clockwise round the open middle and passes under the curved ledge. The quarter below that ledge is floor of 157/8; it is drawn as floor inside the full circle, not on context, because the chamber wall stands all the way round and the game map shows the full circle. On context the fade broke that wall."})
    H.append({"id":"well-"+k,"for":["decorator","reviewer"],"applies_to":{"box":b},"text":
     "The open middle has data-hole: floor of 157/8 shows below it (mg view --of zone). A rim about 1.4 yalm over the floor stands round it, so people probably cannot drop in. The game map gives it no darker fill and leaves its circle open on one side. If it should stay plain, take off data-hole and let the floor go on in it."})
H+=[{"id":"stairs-to-draw","for":["decorator"],"text":"Flights to draw: the northeast and southeast stairs go down from about (1216, 870) and (1216, 1254) clockwise to the west and on to the ledge; the southwest one from about (870, 1216) clockwise to the south and on to the ledge. A short way also leads up to the warp pad from the southeast, between its two side lines."},
{"id":"basin-pool","for":["decorator","reviewer"],"applies_to":B(1111,1111,1184,1184),"text":"The basin has walls and no floor on purpose: its bottom lies 3.5 yalm under the hall behind a rim, the data flags it as water and the game map fills it grey-green. It needs the pool, or it reads as solid. Its shape follows the data; the game map rounds the far end. A honeycomb door shuts it off from the southeast chamber."},
{"id":"warp-pad-ledge","for":["decorator","reviewer"],"meant":True,"applies_to":B(793,793,838,838),"text":"The circle is the edge of the warp pad, 2 yalm over the floor. It is open at the southeast, where the way up runs between two side rails; their free ends are meant."},
{"id":"hall-centre-solid","for":["decorator","reviewer"],"applies_to":B(966,966,1082,1082),"text":"The square in the hall is solid, not a hole: no floor on this map and no mark."},
{"id":"smooth-walls","for":["reviewer"],"text":"The pillars and scallops along the walls, up to 2 yalm deep, are left out on purpose, as on the game map. The corridors keep their true width, about 28 px, wider than on the game map. The lines are new ones along the traced ones, so svgq diff --traced lists the traced ids as dropped; the three it finds no line along are the straight ends of the data at the stairs."}]
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Middle Delkfutt's Tower, 157/9, round r0

There was no feedback and no finding. I drew the hall, its seven chambers, the corridors, the basin and the warp pad.

## On purpose
- The round walls are smooth curves, and the pillars and scallops along them are left out, as on the game map. The corridors have their true width, wider than on the game map.
- The three spiral stairs are full circles with the curved ledge the game map shows. The quarter under the ledge belongs to 157/8. It is drawn as floor and not on `context`, where the fade broke the chamber wall.
- The straight traced lines at the stairs are where the data ends, so they are not drawn.
- The basin has its walls and no floor: the decorator adds the pool.
- The square in the hall is solid and has no mark.
- The two free line ends that lint names are the rails beside the way up to the warp pad.

## Unsure
- The open middle of each spiral is marked as a hole. Floor of 157/8 lies below it, but a rim of about 1.4 yalm probably keeps people from dropping in, and the game map gives it no darker fill.
- E-03 asks for a way that fades out at a passage. The three stairs do not have one, for the reason above.
- Whether the basin is really water: the data flags it, the game map colours it, but no water surface is in the data.
""")
