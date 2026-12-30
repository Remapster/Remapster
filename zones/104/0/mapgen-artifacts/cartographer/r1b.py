p='out/drawing.svg';s=open(p).read()
G=['940,1385 936,1387 932,1391 928,1392 920,1390 912,1389','1420,1321 1415,1325 1411,1328 1408,1328 1400,1326 1396,1325 1391,1325']
o=''.join('<path id="ledge-%d" class="rm-s-wall" data-layer="walls" d="M%s"/>\n'%(324+i,g.replace(' ',' L')) for i,g in enumerate(G))
k=s.index('</g>\n<g id="exits"');open(p,'w').write(s[:k]+o+s[k:])
