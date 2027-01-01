import sys
V={
'A':'<path id="elevator" data-layer="landmarks" class="rm-s-building" d="M978,956 L1008,956 L1008,970 L978,970 Z"/>\n<path id="elevator-ramp-west" data-layer="landmarks" class="rm-s-step" d="M978,958 L973,958 L973,967 L978,967"/>\n<path id="elevator-ramp-east" data-layer="landmarks" class="rm-s-step" d="M1008,958 L1013,958 L1013,967 L1008,967"/>',
'B':'<path id="elevator" data-layer="landmarks" class="rm-s-building" d="M978,955 L1008,955 L1008,958 L1012,958 L1012,967 L1008,967 L1008,970 L978,970 L978,967 L974,967 L974,958 L978,958 Z"/>',
'C':'<path id="elevator" data-layer="landmarks" class="rm-s-building" d="M978,956 L1008,956 L1008,970 L978,970 Z"/>\n<path id="elevator-ramp-west" data-layer="landmarks" class="rm-s-decoration" d="M978,958 L973,958 L973,967 L978,967"/>\n<path id="elevator-ramp-east" data-layer="landmarks" class="rm-s-decoration" d="M1008,958 L1013,958 L1013,967 L1008,967"/>',
}
s=open('scratch/decor.r0start.svg').read()
old='<rect id="elevator" data-layer="landmarks" class="rm-f-paper rm-s-building" x="978" y="956" width="30" height="14"/>'
assert old in s
open('out/decor.svg','w').write(s.replace(old,V[sys.argv[1]]))
