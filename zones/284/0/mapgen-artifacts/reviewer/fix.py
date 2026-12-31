import pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "out" / "report.md"
s = p.read_text()
def r(a, b):
    global s
    assert s.count(a) == 1, a
    s = s.replace(a, b)
r("The three islands reach lists are the gallery (two pieces) and the counter room; both are pale (F-03), and the reasons in the handoffs hold.",
  "reach lists three islands: the hall with its entrance way (440 yalm²), the gallery (96.6) and the counter room (24.3). It passes all three as meant by the handoff `gallery-unreached`. That reason holds for the gallery, and the handoff `counter-room` covers the counter room; both are pale (F-03). The hall is an island only because the data has no exit, which is the finding raised.")
r("The two 6 yalm drops it calls just off a line are the gallery's edge over the entrance way, where",
  "The two drops it calls just off a line, 6.0 yalms at (1180, 798) and 2.0 yalms at (1246, 734), are the gallery's edges over the entrance way, where")
p.write_text(s)
