"""Rule objects carry their settings; two door rules can coexist."""
from dataclasses import dataclass

from ifc_auditor import DoorWidthRule, audit, format_report, load_model


@dataclass(frozen=True)
class ExternalWallRule:
    """External walls need a U-value."""

    id: str = "external_u_value"

    def check(self, element):
        if element.type == "IfcWall" and element.prop("IsExternal"):
            if element.prop("UValue") is None:
                return "external wall without UValue"
        return None


rules = [DoorWidthRule(), DoorWidthRule(min_width=1000, id="exit_door"),
         ExternalWallRule()]
print(rules[1])
print(format_report(audit(load_model("models/small_office.json"),
                          rules=rules)))
