import re
p='out/decor.svg'; s=open(p).read()
for n,y in (('hall',982),('south',1110)):
    s,k=re.subn(r'<rect id="teleporter-%s".*?/>\n<circle id="teleporter-%s-disc".*?/>'%(n,n),
     '<use id="platform-%s" data-layer="decorations" href="#rm-teleporter-aht-urhgan" x="1014" y="%d" width="20" height="20"/>'%(n,y),s)
    assert k==1
open(p,'w').write(s)
