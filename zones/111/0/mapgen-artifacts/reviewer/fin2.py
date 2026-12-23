import json,re
p='out/review-delta.json';d=json.load(open(p))
d['coverage'].update({"K-5":"unchanged; sea still fades before the coast line","K-6":"unchanged; basin edge closed, sea still fades before the coast line"})
d['summary']="The three open findings of the decorator are fixed: both tower arrows start at their stairways and the coast lines meet the cliff. Floor, cliffs and exits are as before and right. One new blemish is left for the decorator, two leaders that run over their towers; the fading sea and the arrival map numbers wait for the owner."
d['new']=[dict(agent='decorator',cell='H-8/b4',box=[988,1054,1024,1088],ids=['exit.zone_line:z33g','exit.zone_line:z33e'],severity='low',category='readability',
 title="Two leaders start in the middle of their tower and cover its drawing",
 text="The leader of the middle tower starts with its dot at (1008,1071), and that of the southwest tower at (880,1200): both dots and the first piece of line lie over the tower's own lines, and svgq.py leaders names tower-middle and tower-southwest as crossed. Right: the dot just beside the tower, as the east tower has it (18 px from the centre), at the side the leader leaves from, for example (990,1071) and (862,1183). Move the leader's start only; the arrow and the label are right where they are. Also in: G-9.")]
d['changes']=[dict(id=i,status=s,why=w) for i,s,w in (
('F001','fixed',"The arrow is 26 px long and starts at the stairway at x 1008; a leader without a head goes to the label. That it crosses the terraces cannot be avoided from there."),
('F002','fixed',"The arrow is 26 px long and stays at the stairway; the line over the road is now a leader without a head."),
('F003','fixed',"coast-1 ends at (1353,983) and coast-2 starts at (1386,1193), both on the cliff's corners; no gap shows."),
('F004','open',"compose drew the sea as before: plain paper still lies between the coast lines and the sea."),
('F005','open',"All seven labels still read (Map #1), and labels.json still calls the number not resolved."),
('F006','open',"brief.md still has Beaucidine; the game's map prints BEAUCEDINE."))]
json.dump(d,open(p,'w'),indent=1)
need=re.search(r'\(42\): (.*?)\. ',open('START.md').read()).group(1).split(', ')
print(set(need)^set(d['coverage']))
