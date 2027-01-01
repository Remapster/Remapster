p='out/drawing.svg'; s=open(p).read()
a='d="M992,566 L992,612 L985,632 L975,649"/>'
assert s.count(a)==1
s=s.replace(a,'d="M973,553 L975,563 L984,574 L991,584 L992,612 L985,632 L975,649"/>')
i=s.index('<path id="wall-te04a1"')
s=s[:i]+'<path id="ledge-2" class="rm-s-wall" data-layer="walls" d="M1146,1396 L1149,1410 L1165,1427"/>\n'+s[i:]
open(p,'w').write(s)
