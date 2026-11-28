"""What survives a trip through JSON, and what does not."""
import json

data = {
    "grid": ("A", 7.2),
    "levels": {0: "L00", 1: "L01"},
    "name": "Bölüm",
    "ratio": 0.1 + 0.2,
}
text = json.dumps(data)
back = json.loads(text)
print(text)
print(back["grid"], back["levels"])
print(back == data)
print(json.dumps({"name": "Bölüm"}, ensure_ascii=False))
print(json.dumps({"b": 1, "a": [1, 2]}, indent=2, sort_keys=True))
try:
    json.dumps({"ratings": {"EI30", "EI60"}})
except TypeError as err:
    print("TypeError:", err)
