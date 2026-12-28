import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update({"J-9":"ring and treads of the southeast stair even","I-10":"corridor joins the ring; foot of the stair open; ledge-2 is the top to 157/9, as meant","J-10":"foot and outer ring clean; the free end at 1216,1235 is the open side of the stair"})
d['summary']="All six findings are fixed: the northwest stair has its whole outer wall, the floor's name stands above the tower, the tower's outline steps back, and the ring in the round room is gone. Every way is open and every wall joins. Nothing new was found."
d['new']=[]
f=lambda i,w:{"id":i,"status":"fixed","why":w}
d['changes']=[
f("F001","the floor of the way is on floor-L0 now and does not fade; it runs evenly up to wall-1, with no strip"),
f("F002","wall-1 closes the ring itself; the line has even strength and meets its start at 836,813 with no gap"),
f("F003","Eighth Floor stands at 1024,417, between two grid lines and clear of the tower's outline"),
f("F004","the outer wall runs whole from 775,832 to 830,777 and joins the hall's wall and wall-1; floor and treads go up to the rim, as the game map has the ring"),
f("F005","the outline has data-unreached and is drawn paler; shape and place are as before"),
f("F006","the circle is gone, the hole stays and is filled to its line")]
json.dump(d,open(p,'w'),indent=1)
