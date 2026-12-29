import re,json
D="M862,1024 C864,1021 869,1020 871,1023 C873,1026 872,1029 870,1031 C869,1034 867,1037 862,1037 C857,1037 855,1033 857,1029 C858,1027 861,1027 862,1024 Z"
def mv(dx,dy): return re.sub(r"(\d+),(\d+)",lambda m:f"{int(m[1])+dx},{int(m[2])+dy}",D)
C=[]
def c(i,s,w): C.append({"id":f"F{i:03d}","status":s,"why":w})
w="The corridors are 18 px wide and the chambers full octagons 54 px across, as on the other maps"
c(1,"fixed",w+". The short wall ends at the chamber mouths may stay: 275/6, 275/7, 275/8, 275/9, 275/11 and 275/16 have them too, and there is a frame in 3D.")
for i in (2,3,4,5,6,7,8,10,11): c(i,"fixed",w+", and the passages meet those of the maps beside it.")
c(9,"open","The refusal is right about the data, and my reason in r0 was wrong. I looked straight down at 880,860: the feet of the walls stand about 12.5 px apart, and the 18 px floor runs on behind them. 275/11 measures the same. What stays is the difference between the maps (Z-01): all fifteen others now draw 18 px, the width nearest to the game map, and 275/12 is the only narrow one, so its corridors change width at the passages to 275/10, 275/11 and 275/14. You offered to widen on a word from here: please do. Right: every corridor 18 px wide, the chambers octagons 54 px across, the doorways at 12 px. The editors are told in the report that 18 px is wider than the walls people see.")
c(12,"fixed","The corridor is open at its end and fades out, as on 275/5, 275/9 and 275/14.")
c(13,"fixed","The corridor is open at its end and fades out, as on 275/5, 275/9 and 275/14.")
c(14,"fixed","The corridor is open at its end and fades out, as on 275/5, 275/9 and 275/14.")
c(15,"fixed","The arrow crosses the ledge from the high floor to the low one, as on 275/1 and 275/7. The west hall has no room for its two; that was asked only if they fit.")
c(16,"fixed","The arrow crosses the ledge from the high floor to the low one, as on 275/1 and 275/7.")
for i,m in ((17,"275/4"),(18,"275/4"),(19,"275/4"),(20,"275/4")): c(i,"fixed",f"Every ledge has its arrow from the raised side to the ramp, as on {m}.")
def r(i,ids,ps,was):
    c(i,"open",f"The root is there, but {was}, and the five maps with a root show four or five different shapes. No role could see 275/8, which is my fault: I gave no path. One landmark has one drawing (Z-01). Right: the path of 275/8 moved to this place, same classes. "+" ".join(f'{a}: d="{mv(*p)}"' for a,p in zip(ids,ps)))
r(21,["roots"],[(380,60)],"as a cross with square ends")
r(22,["roots"],[(192,156)],"as a shape with four arms")
r(23,["roots","roots-north"],[(32,0),(96,-256)],"as a star with six points")
r(24,["great-root (a path in place of the circle)"],[(224,-132)],"as a plain circle")
c(25,"fixed","The ring is gone and the floor is whole under the root.")
for i in range(26,31): c(i,"fixed","The ways past the passages have solid sides that fade out, as on the maps they lead to.")
c(31,"open","Still so: only 275/1 and 275/2 have a map number under the title.")
new=[{"map":"275/9","role":"decorator","cell":"G-9","box":[892,1125,964,1163],"ids":["stair-long-hall-1","stair-long-hall-2"],"severity":"low","category":"wrong","title":"Stair lines on the ramp of the long hall",
"text":"Two V-shaped stair lines cross the long hall. In 3D from 928,1190 looking north there are no steps there, only a V-shaped band in the paving at the top of the ramp. The same hall on 275/3 (F-10), 275/5 (H-7) and 275/8 (G-6) has the same band and is drawn as plain floor. A ramp without steps is plain floor (F-08), and one kind of hall has one drawing (Z-01). Right: both lines gone."}]
json.dump({"format":"remapster-review-delta/1","summary":"The maps now fit together: the ways to the middle are open on all of them, the drops have their arrows and the ways past passages look alike. 275/12 is the only map left with narrow corridors, the roots still have a different shape on each map, and 275/9 has stair lines where the same hall elsewhere is plain.","new":new,"changes":sorted(C,key=lambda x:x["id"])},open("out/review-delta.json","w"),indent=1)
print(len(C),mv(380,60)); 
