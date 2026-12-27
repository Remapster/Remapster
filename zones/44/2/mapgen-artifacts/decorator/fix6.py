s=open('scratch/build.py').read()
s=s.replace("else 'A'","else 'G'")
s=s.replace("W58=P('wall-58');","""EN=['662,1152','656,1142','648,1137','642,1130']; ES=['662,1210','652,1214','645,1222','640,1232']
if V=='G':
    north=['1102,712','1080,684','1024,672','972,684','950,712']; west=EN[1:]+['606,1124','590,1150','584,1181','590,1212','606,1238']+ES[:0:-1]
    add('coast','<path id="coast.west-channel" class="rm-s-decoration" data-layer="decorations" d="M'+' L'.join(EN)+' M'+' L'.join(ES)+'"/>')
W58=P('wall-58');""",1)
open('scratch/build.py','w').write(s)
