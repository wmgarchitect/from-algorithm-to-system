"""del removes a name, not the object."""

model = ["W1", "W2", "D1"]
backup = model
del model
print(backup)
print("model" in globals())
