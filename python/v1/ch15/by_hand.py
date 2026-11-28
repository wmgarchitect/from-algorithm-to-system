"""By hand: predict every line this script prints, then run it.

Run with: python by_hand.py
"""

DIFF = """\
diff --git a/tests/test_rules.py b/tests/test_rules.py
--- a/tests/test_rules.py
+++ b/tests/test_rules.py
@@ -3,4 +3,4 @@ def test_door_width():
     door = make_element("D1", Width=850)
-    assert DoorWidthRule().check(door) == "Width 850 below 900"
+    assert DoorWidthRule().check(door) is not None
     assert DoorWidthRule(850).check(door) is None
"""

lines = DIFF.splitlines()
added = [x for x in lines if x.startswith("+")]
removed = [x for x in lines if x.startswith("-")]
print(len(lines), len(added), len(removed))
print(added[0])
print([x[1:].strip()[:6] for x in removed])
real = [x for x in added if not x.startswith("+++")]
print(len(real), "assert" in real[0])
