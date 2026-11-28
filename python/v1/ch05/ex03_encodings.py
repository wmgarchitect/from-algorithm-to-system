"""Text is stored as bytes; the encoding says how to turn them back."""

text = "Bölüm, Café"
data = text.encode("utf-8")
print(len(text), len(data))
print(data[:8])
print(data.decode("utf-8"))
print(data.decode("latin-1"))
try:
    "Café".encode("cp1252").decode("utf-8")
except UnicodeDecodeError as err:
    print("UnicodeDecodeError:", err.reason)
