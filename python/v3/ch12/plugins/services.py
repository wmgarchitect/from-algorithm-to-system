"""Rules from the building services team."""


def register(rule):
    @rule("MEP-01", applies_to="duct")
    def duct_sized(el):
        return None if el["size"] else "duct not sized"
