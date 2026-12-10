"""Rules from the structural team."""


def register(rule):
    @rule("STR-01", applies_to="beam", severity="warning")
    def beam_depth(el):
        if el["depth"] < el["span"] * 1000 / 20:
            return f"depth {el['depth']} below span/20"
        return None

    @rule("STR-02", applies_to="beam")
    def beam_load(el):
        return "no load case" if not el["load"] else None
