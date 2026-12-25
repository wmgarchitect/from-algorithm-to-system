"""Predict every line before you run it."""

from step import parse_line, parse_value, refs, split_args

print(split_args("'a,b',(1,(2,3)),$"))
print(len(split_args("'it''s, here',#4")), split_args(""))
print(parse_value(".F."), parse_value(".NOTDEFINED."), parse_value("$"))
print(parse_value("12"), parse_value("12."), parse_value("'12'") + "0")
print(parse_value("((#1,#2),(#3))"))
inst = parse_line("#9=IFCX('#7',(#3,IFCY(#4)),*,#9)")
print(inst.id, len(inst.args), sorted(refs(inst.args)))
