"""Three statements, read one argument at a time."""

from step import parse_line

LINES = [
    "#11=IFCBUILDINGSTOREY('1QoaIDjonJk8wmOA6XigCf',$,'First',$,$,$,"
    "$,$,.ELEMENT.,3200.)",
    "#13=IFCRELAGGREGATES('1xRbQEsQPIkO5aIay_8Ou3',$,$,$,#10,(#11))",
    "#21=IFCPROPERTYSINGLEVALUE('SelfClosing',$,IFCBOOLEAN(.T.),$)",
]
for line in LINES:
    inst = parse_line(line)
    print(f"#{inst.id} {inst.entity}: {len(inst.args)} arguments")
    for n, arg in enumerate(inst.args):
        if arg is not None:
            print(f"   {n}: {arg!r}")
