"""raise ... from err keeps the original cause in the traceback."""


class ModelError(Exception):
    pass


def load_width(pset, element_id):
    try:
        return int(pset["Width"])
    except (KeyError, ValueError) as err:
        raise ModelError(f"{element_id}: bad Width") from err


try:
    load_width({"Width": "85O"}, "D3")
except ModelError as err:
    print("error:", err)
    print("cause:", repr(err.__cause__))
