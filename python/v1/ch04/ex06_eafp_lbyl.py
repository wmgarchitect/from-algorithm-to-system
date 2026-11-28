"""Ask first, or try and handle the failure: two styles."""

pset = {"FireRating": "EI30", "Width": 900}


def height_lbyl(pset):
    if "Height" in pset:
        return pset["Height"]
    return None


def height_eafp(pset):
    try:
        return pset["Height"]
    except KeyError:
        return None


print(height_lbyl(pset), height_eafp(pset))
pset["Height"] = 2100
print(height_lbyl(pset), height_eafp(pset))
print(pset.get("Depth"))
