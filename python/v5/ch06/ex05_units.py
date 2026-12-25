"""The same door, in three models with three length units."""

import annex
import clinic_data
from units import declared, scale

models = {
    "clinic": clinic_data.build(),
    "annex": annex.build(),
    "annex in feet": annex.build("FEET", metric=False),
}
for name, model in models.items():
    units = declared(model)
    door = model.by_type("IfcDoor")[1]
    width = door.OverallWidth
    print(
        f"{name:14}{units['LENGTHUNIT']:11}{units['AREAUNIT']:14}"
        f"scale {scale(model):<7}"
        f"{door.Name} is {width:g} wide = "
        f"{width * scale(model):.3f} m"
    )
