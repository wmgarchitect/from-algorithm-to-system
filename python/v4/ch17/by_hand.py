"""Predict every line before you run it."""

from model import add_layer, layer_counts, new_model, unit_name

model = new_model("mm", tolerance=0.01)
print(unit_name(model))
print(model.Settings.ModelAbsoluteTolerance * 0.001)
a = add_layer(model, "Site::Trees")
b = add_layer(model, "Site::Roads")
c = add_layer(model, "Site::Trees")
print(a, b, c)
print(list(layer_counts(model)))
print(add_layer(model, "Site"))
