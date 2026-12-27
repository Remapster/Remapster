p='out/report.md'; t=open(p).read(); i=t.index('- drops:')
t=t[:i]+"- drops: 74 spots with no line and 19 with a line just off, the tallest 3.8 yalms. I measured how far each lies from a drawn wall or shore line. All are the foot of the rock within 18 px of a drawn wall, the shore, the great tree's trunk, or floor past the exit, whose wall is drawn or left out on purpose. The list does not name the falls in the three passages.\n"
open(p,'w').write(t)
