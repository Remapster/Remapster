import json
t=json.load(open('scratch/b.json')); ops=t['trims'][0]['ops']
ops[0]['names']=["_tab_w01*","_tab_sugi*","_rat_w05p_m"]
for b,w in [
 ([253,312,270,331],"rock over the tunnel from the middle ground down to the south"),
 ([205,221,214,230],"rock over the tunnel mouth at G-7, the way behind the door _0p2"),
 ([154,205,161,214],"rock over the tunnel to the door _0p3"),
 ([170,207,179,214],"rock over the tunnel mouth at F-7, the way behind the door _0p3"),
 ([346,261,353,270],"rock over the tunnel mouth to Tavnazian Safehold at K-8"),
 ([354,314,361,323],"rock over the tunnel mouth to Tavnazian Safehold at K-10"),
 ([226,341,233,350],"rock over the tunnel to the door _0p1"),
 ([237,122,245,126],"rock over the way to Sacrarium"),
 ([274,359,283,365],"rock over the tunnel mouth at I-11, the way to the door _0p0"),
 ([166,231,173,237],"roof of the hut at E-8, floor inside"),
 ([316,331,324,339],"roof of the hut at J-11, floor inside")]:
    ops.append({"op":"cut","above":3,"box":b,"why":w})
json.dump(t,open('out/trim.json','w'),indent=1)
