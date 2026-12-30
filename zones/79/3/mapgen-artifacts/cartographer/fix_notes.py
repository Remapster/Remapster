for p,a,b in [('out/report.md',"at six places show a step of about 2 yalms at each, so no way up was closed.","at eight places between x 1063 and 1087 show a step of 1.3 to 2 yalms at each, over the climb of 1, so no way up was found there. West of x 1063 the line is as it was and was not measured again."),
('out/handoff.json',"The bank is about 2 yalms high and closed all along.","The bank steps up 1.3 to 2 yalms at each of the eight places measured between x 1063 and 1087; the climb is 1.")]:
    s=open(p,encoding='utf-8').read(); assert s.count(a)==1
    open(p,'w',encoding='utf-8').write(s.replace(a,b))
