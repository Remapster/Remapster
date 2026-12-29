import pathlib
def sub(f,a,b):
    p=pathlib.Path(f); s=p.read_text(); assert s.count(a)==1,(f,a); p.write_text(s.replace(a,b))
sub('out/decor.svg','<g id="rocks" data-name="Rocks">\n</g>\n','')
sub('out/handoff.json',"The game map draws only the cave's walls and crack lines, and prints no name but the title.","The game map draws only the cave's walls and some crack lines, and prints no name but the title. The crack lines and the standing rocks are left out of the floorplan on purpose (F001, F002), so I do not draw them as decor either.")
sub('out/report.md','(Ghoyu\'s Reverie), r0\n\nNo feedback and no findings this round.\n','''(Ghoyu's Reverie), r1

No feedback and no findings for me in r0 or r1.

**r1:** the cartographer took out the crack lines and the standing rocks and made the pits longer (F001, F002). I looked at the new preview: nothing of mine is touched, and I do not draw the lines or rocks again as decor. I only took the empty group "rocks" out of `decor.svg`, as the floorplan no longer has it.

**r0:**
''')
