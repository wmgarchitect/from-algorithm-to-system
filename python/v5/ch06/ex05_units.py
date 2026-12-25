"""The same door, in three models with three length units."""

import annex
import clinic_data
from units import declared, scale

models = {
    "clinic": clinic_data.build(),
    "annex": annex.build(),
    "annex in feet": annex.build("FEET", metric=False),
}
print(
    f"{'model':15}{'lengths in':12}{'areas in':14}{'scale':8}one door"
)
for name, model in models.items():
    units = declared(model)
    door = model.by_type("IfcDoor")[1]
    width = door.OverallWidth
    print(
        f"{name:15}{units['LENGTHUNIT']:12}{units['AREAUNIT']:14}"
        f"{scale(model):<8}{width:g} = {width * scale(model):.1f} m"
    )
