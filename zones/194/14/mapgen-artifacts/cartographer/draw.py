p='out/drawing.svg'; t=open(p).read().replace('</svg>','').rstrip()
ring='M636,796 A28,28 0 1 0 636,804'
t+=f'''
<g id="tower-chamber" data-name="Tower chamber">
<path id="floor-chamber" class="rm-f-floor_built" data-layer="floor-L0" d="{ring} L643,810 L662,810 L662,790 L643,790 Z"/>
<path id="wall-t336c6" class="rm-s-wall_built" data-layer="walls" d="{ring}"/>
<path id="wall-t8c59e" class="rm-s-wall_built" data-layer="walls" d="M636,796 L643,790 L662,790 L662,795"/>
<path id="wall-td7a5a" class="rm-s-wall_built" data-layer="walls" d="M636,804 L643,810 L662,810 L662,805"/>
</g>
<g id="tunnel" data-name="Tunnel">
<path id="floor-tunnel" class="rm-f-floor_field" data-layer="floor-L0" d="M662,792 L672,793 L681,791 L696,793 L704,791 L704,809 L695,806 L682,805 L676,808 L662,808 Z"/>
<path id="floor-tunnel-east" class="rm-f-floor_field" data-layer="context" d="M704,791 L738,791 L738,809 L704,809 Z"/>
<path id="wall-tunnel-north" class="rm-s-wall" data-layer="walls" d="M662,792 L672,793 L681,791 L696,793 L704,791"/>
<path id="wall-tunnel-south" class="rm-s-wall" data-layer="walls" d="M662,808 L676,808 L682,805 L695,806 L704,809"/>
</g>
</svg>
'''
open(p,'w').write(t)
