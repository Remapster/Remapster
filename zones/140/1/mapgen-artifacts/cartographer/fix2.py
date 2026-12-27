s=open('scratch/build.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a)
    s=s.replace(a,b)
# ids stay as in r0
r("    M={}\n","    M={};import json;OLD=json.load(open('scratch/names.r0.json'));n=max(int(v[5:]) for v in OLD.values() if v[5:].isdigit())\n    for v in OLD.values():\n        if v.startswith('wall-t'):used[v.split('.')[0]]+=1\n")
r("i=tid(p);M[name]=i","i=OLD.get(name) or tid(p);M[name]=i")
r("    src=open('drawing.svg').read();head=src[:src.index('</svg>')]","    src=open('drawing.svg').read();head=src[:src.index('</style></defs>')]+'</style></defs>\\n'")
# F004
r("945,979 960,980'","945,979 960,980 970,981 980,980'")
# F003
r("1113,1013 1117,1028 1121,1037 1095,1031 1069,1031'","1113,1013 1116,1028 1130,1030 1144,1034 1138,1037 1121,1037 1095,1031 1069,1031'")
r("1170,1030 1150,1032 1132,1037'","1170,1030 1152,1031 1144,1034'")
r("ln('cave-iw'","ln('g-tongue','low-ground','1116,1028 1121,1037',W,'walls-hidden')\nln('cave-iw'")
r("g-sh sh-n sh-e sh-eh sh-e2 pl-e'","g-sh sh-n sh-e sh-eh sh-e2 pl-e g-tongue'")
r("'1150,900 1020,1050'","'1150,900 1020,1050 1126,1033'")
# F001
r("'746,929 753,937 752,941 743,945 729,945'","'733,912 742,915 748,921 751,930 754,937 751,942 743,946 729,945'")
r("'812,1185 817,1194 814,1200 813,1208'","'799,1174 807,1178 813,1186 818,1194 814,1200 804,1204 789,1208'")
# F002
r("870,1028 873,1013'","870,1028 873,1013 886,1004'")
r("'rv-s','river','873,1013 886,1004","'rv-s','river','886,1004")
r("'886,1004 873,1013',","")
open('scratch/build.py','w').write(s)
h=open('out/handoff.json').read()
h=h.rstrip()[:-1].rstrip()+""",
{"id":"spurs","for":["decorator","reviewer"],"meant":true,"text":"The rock spur at (742,930) is a lookout on the hillside, 3 to 6 yalms and more above the camp. The line goes all round it, as on the game map, and its floor stays. The data lets people climb its steep side.","applies_to":{"box":[724,908,758,950]}},
{"id":"spur-by-the-hut","for":["decorator","reviewer"],"meant":true,"text":"The same kind of lookout at (806,1190), north of the round hut. The line goes all round it and its floor stays. The data lets people climb its steep side.","applies_to":{"box":[786,1170,822,1210]}},
{"id":"plateau-tongue","for":["decorator","reviewer"],"text":"The plateau's tongue at its south-east corner lies about 34 yalms over the low ground and over the mouth of the blind cave at (1126,1037). The low ground's wall under its south side has no dashed line: it would run on the tongue's own edge.","applies_to":{"box":[1112,1026,1146,1040]}}
]
"""
open('out/handoff.json','w').write(h)
