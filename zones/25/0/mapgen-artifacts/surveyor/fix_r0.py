def sub(p, prs):
    s = open(p, encoding='utf-8').read()
    for a, b in prs:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    open(p, 'w', encoding='utf-8', newline='\n').write(s)
sub('out/handoff.json', [
 ("With nothing removed, cliff tops 0 to 16 yalm high cover them. The shore is the foot of the cliffs south of them, as the finished map has it.",
  "With nothing removed, high ground up to about 17 yalm covers them. The shore is the outer foot of those cliffs, not the edge of these patches.")])
sub('out/report.md', [
 ("since the shore of the finished map is right and a new trim would move the ground under every later role.",
  "since no walkable floor is affected and a new trim would move the ground under every later role."),
 ("I probed four of the pieces in the sky, not each one.",
  "I probed five of the pieces in the sky, not each one.\n- The finished map is not in this folder either, so I did not see whether its sea keeps clear of the four places under the cliffs.")])
