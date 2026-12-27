import re,sys,subprocess
base=open("scratch/base.svg").read()
i=base.index('<g id="way-to-pashhow"');j=base.index("</g>",i)
def go(name,west,stubs):
    t=base[:i]+'<g id="way-to-pashhow" data-name="Way to Pashhow Marshlands">\n'+west+"\n"+base[j:]
    t=stubs(t);open("out/drawing.svg","w").write(t)
    print(subprocess.run(["./mg","compose","147/1","--preview"],capture_output=True,text=True).stdout[-600:])
    from PIL import Image
    subprocess.run(["./xi","crop","147","1","520,680","1060,1030","--zoom","2","--maps","map","--out","scratch/"+name])
F='<path id="floor-%d" class="rm-f-floor_field" data-layer="context" d="%s"/>'
o=re.findall(r' d="([^"]+)"',base[i:j])
print(o)
go("v1",F%(90,"M614,776 L560,776 L560,944 L614,944Z"),lambda t:t.replace(' data-covered="yes"',''))
go("v2","\n".join(F%(90+n,d) for n,d in enumerate(["M614,776 L530,776 L530,842 L614,842Z","M614,890 L530,890 L530,944 L614,944Z"]))+F%(95,o[-1]),lambda t:t.replace('class="rm-f-paper" data-layer="context" data-covered="yes"','class="rm-f-floor_field" data-layer="context" data-covered="yes"'))
