s=open('scratch/build.py').read()
a="    north=['1102,712','1080,684','1024,672','972,684','950,712'];"
assert a in s
s=s.replace(a,"    NE=['1092,744','1101,738','1112,736','1122,726','1132,722']; NW=['960,744','950,737','940,735','931,725','920,721']\n    north=NE[1:]+['1140,690','1112,664','1070,650','1024,646','978,650','936,664','910,690']+NW[:0:-1];")
s=s.replace("""' M'+' L'.join(ES)+'"/>')""","""' M'+' L'.join(ES)+'"/>')
    add('coast','<path id="coast.north-mouth" class="rm-s-decoration" data-layer="water" d="M'+' L'.join(NW)+' M'+' L'.join(NE)+'"/>')""")
s=s.replace('id="coast.west-channel" class="rm-s-decoration" data-layer="decorations"','id="coast.west-channel" class="rm-s-decoration" data-layer="water"')
open('scratch/build.py','w').write(s)
