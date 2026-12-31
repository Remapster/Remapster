import json
D=["decorator","reviewer"]
def e(i,t,b,f=D): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
json.dump([
e("palace-closed","The palace building still stands and its front door is shut, but the rooms behind it are gone from the data, so the floor behind the front wall is taken out. A landmark of the building can stay on the bare land; no name or leader should promise a way in.",[949,552,1099,615]),
e("upper-corridor-gone","The hall's upper corridor and the room it led to are gone. The gallery ends at a shut door at y 798. The lower corridor under it now lies open to view, so its walls are solid instead of dashed. Take out anything the original drew on the upper corridor.",[1002,707,1046,806]),
e("hall-side-rooms-gone","The rooms west and east of the hall are gone; the two small vestibules end at shut doors. Take out what the original drew in the rooms.",[902,790,1146,845]),
e("embassies-gone","The embassy rooms and the back passages between them are gone. Each of the three porches in the lower court now ends at its shut door, drawn as a closed dashed line under the balcony. The embassies' names, leaders and furniture have to go.",[892,1056,1158,1296]),
e("south-exit-gone","The exit to the south is gone. An unseen wall closes the gate at y 1365, so the floor ends there with a wall, though a 3D view shows some corridor behind it. The gate tower's outline (wall-16) still stands in the data and stays. No exit name or arrow.",[990,1338,1058,1426]),
e("lift-exit-gone","The Residential Area exit at the lifts is gone. People can still step into the two alcoves, which have solid back walls. They are drawn as one closed recess, as the pillar between them is only about 4 px wide. No exit name or arrow.",[1155,1229,1206,1280]),
e("dynamis-exit","The only exit, to Ru'Lude Gardens, is set by hand in the middle of the lower floor by the auction house. No way leads out through a wall there, so no wall is opened. The marker at 810,1126 stands on drawn floor.",[797,1104,858,1141]),
e("west-plaza-ground","The brief lists new and gone ground here. It belongs to the embassy rooms below the plaza; the plaza itself is as in the original, so its walls and floor stay.",[884,1156,944,1268],["reviewer"]),
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Cartographer, 297/0, round r0

No remarks and no findings. The drawing is the original's (243/0), changed only where this map differs.

## Changed
- Palace (H-5): the floor behind the front wall is out; the front wall stays closed.
- Hall (H-6): the upper corridor is out and the gallery is closed at its door. The lower corridor's walls are solid now, and the ring round the hall runs up to them.
- Side rooms of the hall (G-6, I-6): their floor is out; the vestibules stay.
- Embassies (G-9, H-10, I-9): all six rooms and three back passages are out; the three porches are closed at their doors.
- South exit (H-11): the floor ends at the unseen wall, with a wall across it; the way beyond is out.
- Lift exit (I-10): the way beyond is out; the alcoves are one closed recess.

## Left on purpose
- The west plaza (brief, place 2): the new ground lies below the plaza, and the plaza looks the same.
- The gate tower's outline in the south, which still stands.
- Five loose ends, islands and most drops that `svgq.py finish` names are in the approved original too. Of the new drops, those in the `below` trim are the empty space where the embassies were, cut open by the trim. The small ones in the palace court and by the auction counter are planters and shelf ends, drawn as in the original.

## Unsure of
- Whether an editor wants the palace, which people can no longer enter, to keep its landmark.
- The exit to Ru'Lude Gardens is set by hand; I opened no wall for it.
- The two lift alcoves as one recess: the pillar between them is left out as too small.
""")
