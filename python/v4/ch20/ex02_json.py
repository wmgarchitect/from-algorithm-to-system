import json
import math

request = {
    "columns": [[0, 0], [6, 0], [0, 6], [6, 6]],
    "slab": {"width": 6, "depth": 6},
}
text = json.dumps(request)
print(text)
print(json.loads(text) == request)

# JSON has no NaN or infinity, but Python writes them by default
print(json.dumps({"area": math.nan}))
try:
    json.dumps({"area": math.nan}, allow_nan=False)
except ValueError:
    print("refused with allow_nan=False")

# and Python reads them back, so a check must look for them
value = json.loads('{"width": NaN}')["width"]
print(value, math.isfinite(value))

# True is an int in Python, so isinstance alone lets it through
print(isinstance(True, (int, float)), type(True) is bool)
