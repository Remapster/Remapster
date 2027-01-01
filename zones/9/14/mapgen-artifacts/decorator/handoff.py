import json
p="out/handoff.json"; h=json.load(open(p))
for e in h:
    if e["id"]=="platform-and-rubble":
        e["text"]=("The raised platform in the southwest room and the fallen blocks across the southeast corridor are in the 3D view but not on the game's map. "
        "The platform has no inner line: in 3D its rim is flat paving, and the steps explain the shape. The blocks keep their shapes and places, as remark southeast-corridor-closed asks. "
        "They stay at full strength beside the pale walls on purpose: they show why the corridor is closed.")
h.append({"id":"wall-3-under-block","for":["cartographer","reviewer"],"applies_to":{"box":[1168,1136,1230,1168]},
"text":"wall-3 reads badly where it crosses the drawn blocks, so it needs the other bend that handoff rubble offers. It runs through rubble-block (x 1189 to 1199, y 1147 to 1161), whose fill hides about 15 px of it: on the preview the line is two short stubs with a block between them, not one wall. It also touches the west tip of rubble-slab at (1200, 1144). decor-check names the block. "
"A course that clears all blocks, along the west side of the whole heap: (1192, 1139), (1186, 1147), (1175, 1155), (1175, 1165). Measured from the middle of the line it keeps 4.8 px or more from every block. wall-tb9737 and wall-4 then meet at (1192, 1139), wall-2 and wall-4 at (1175, 1165). "
"There is no room for the line between the blocks: rubble-stone and rubble-block are 4 px apart. I did not move or cut a block, as they are to keep their shapes and lie where the heap has them. I have not seen this course composed."})
h.append({"id":"heap-climb","for":["reviewer"],"applies_to":{"box":[1180,1136,1230,1168]},
"text":"The 3D view shows no open way past the heap, so the closing is right by E-01. What speaks against it: on the north side the leaning slab starts less than 1 yalm above the floor in places (about x 1201 to 1204), rises at roughly 40 degrees to -29.7 and ends in a drop of about 2.3 yalm to the east. That is within the climb limits of the brief (1 yalm, 50 degrees), and the floor data runs on under the heap. So someone may be able to scramble over it from west to east. Only a try in the game can tell; if it works, the wall line and the pale walls have to go."})
json.dump(h,open(p,"w"),indent=2,ensure_ascii=False); open(p,"a").write("\n")
