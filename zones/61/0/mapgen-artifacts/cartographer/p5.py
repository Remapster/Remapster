s=open('scratch/build.py').read()
for a,b in (("'598,1167 545,1168","'576,1167 545,1168"),("'598,1161 598,1173'","'576,1161 576,1173'"),("ctx('598,1167 630,1167'","ctx('576,1167 582,1171 583,1182 577,1197'")):
    assert a in s,a; s=s.replace(a,b)
open('scratch/build.py','w').write(s)
h=open('scratch/hand.py').read()
def line(k,new):
    global h
    i=h.index("B('"+k+"'"); j=h.index("\n",i); h=h[:i]+new+h[j:]
line('bent-exit-ways',"B('bent-exit-ways',D,'The ways past z1p4, z1p8, z1pc and z1pe run straight on in the data, under a canyon or out to sea. Here they bend aside in the rock, so that their dashes do not cross a canyon wall, open floor or the coast. At z1pe the bend starts about 22 px before the exit line, at (576, 1167); the arrow belongs at the new end, about (577, 1197).',[556,752,1180,1236]),")
line('south-islet-floor',"B('south-islet-floor',R,'The brief calls this floor a room behind door _1p7. It is open ground on the game map and in the texture, so it is natural floor. No path in the data reaches it, so its lines are the paler ones for land players cannot reach. One hint against that: a small stone object stands here (_1p7, 1150, 1489), and its like stands at the south tip of the main island (_1p6, 1152, 1327), facing it across the water. If the two are a way over, the lines go back to full strength.',[1120,1474,1176,1528],True),")
open('scratch/hand.py','w').write(h)
import json
r=[('F002','fixed','Drawn as ledge-5, along the dark face in the texture, open to the north-east.',['ledge-5']),
('F005','fixed','The way now leaves the tunnel at (576, 1167) and bends south inside the coast to about (577, 1197). No floor or dashes lie on the water, and the coast runs through unbroken. The handoff bent-exit-ways tells the decorator where the arrow belongs.',['floor-69','floor-65','wall-93','wall-94']),
('F006','fixed','ledge-1 now starts on the canyon\'s north wall and follows the whole face. It also goes on at its south end to (1111, 1202), where the texture shows the face ending.',['ledge-1']),
('F008','fixed','ledge-2 now follows the whole face, from the canyon\'s east wall to (1453, 1031). ledge-3 had the same fault and now follows its face to (1544, 787).',['ledge-2','ledge-3']),
('F009','fixed','Measured again: 24 yalm on both sides, and only a thin strip at 26 between. ledge-4 is gone.',['ledge-4']),
('F011','fixed','wall-106 and wall-107 now have data-unreached. I know of no way in. One hint that there may be one: _1p7 on this islet and _1p6 at the south tip of the main island are the same small stone object, facing each other across the water. The handoff south-islet-floor says so, in case an editor knows.',['wall-106','wall-107'])]
json.dump([dict(id=a,reply=b,text=c,changed=d) for a,b,c,d in r],open('out/replies.json','w'),indent=1)
