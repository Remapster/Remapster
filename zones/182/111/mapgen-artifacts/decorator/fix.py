import pathlib
p=pathlib.Path(__file__).with_name("gen.py"); t=p.read_text()
t=t.replace('O = "M805','I = "M811,1257 L862,1257 L876,1271 L876,1322 L862,1336 L811,1336 L797,1322 L797,1271 Z"\nO = "M805',1)
t=t.replace('d="{O} {W}"','d="{O} {I}"').replace('"tree",1342,1098','"tree",1342,1103')
p.write_text(t)
