import json,re
n=len(re.findall('id="stairs-ramp-',open('out/decor.svg').read())); assert n==38
ids=['stairs-ramp-%d'%i for i in range(1,41)]
json.dump([{"id":"F001","reply":"fixed","text":"Drawn anew, 38 lines on the new walls. The gaps at the inner wall are now 3.8 to 4.7 px, in the middle of the flight 4.0 to 6.4 px. The fan now starts at both ends of the flight and at the middle of the south side, not only at the corners. Fewer lines in the bends alone did not work: where the middle gap passes about 6.5 px, compose adds a line half way, and the inner wall is crowded again. It adds none now. stairs-ramp-39 and stairs-ramp-40 are gone.","changed":ids}],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='ramp-is-stairs':
        e['for']=['reviewer']
        e['text']="The U in the south is a flight of real steps, about 0.25 yalm high and 1 yalm deep; the cartographer's r1 entry ramp now says so too. It is drawn with fewer lines than steps (F-08). The lines are fanned over the whole U, so those on the straight sides slant a little: with parallel lines there, the lines at the inner corners stand closer than 4 px, or compose adds lines between them."
json.dump(h,open('out/handoff.json','w'),indent=1)
