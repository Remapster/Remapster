p="out/notes.md"
t=open(p).read() if __import__("os").path.exists(p) else ""
t=t.replace("# Zone 9, review 1: what I am unsure of","# Zone 9, review 2: what I am unsure of")
t=t.replace("- **9/16.** It shares that picture too, but has no cut passages, so I ask for its Beaucedine Glacier label to go whatever the answer above is.\n","- **9/16.** It shares that picture too, but has no cut passages. Its Beaucedine Glacier label is out now, which holds whatever the answer above is.\n- **9/6, the lift.** The shaft passes behind a parapet with short gaps. I took it that nobody boards the lift at this level, but the data does not say.\n")
open(p,"w").write(t); print(t)
