"""Two levels: update inside update."""

from nested import clean_text, update

door = {
    "tag": "D-07",
    "width": 900,
    "props": {"FireRating": " ei30 ", "IsExternal": False},
}


def clean_rating_by_hand(door):
    props = door["props"]  # get
    rating = props["FireRating"]  # get
    new_rating = clean_text(rating)  # modify
    new_props = dict(props, FireRating=new_rating)  # set
    return dict(door, props=new_props)  # set


def clean_rating(door):
    def fix_props(props):
        return update(props, "FireRating", clean_text)

    return update(door, "props", fix_props)


def update2(d, key1, key2, modify):
    def fix_inner(inner):
        return update(inner, key2, modify)

    return update(d, key1, fix_inner)


print(clean_rating_by_hand(door) == clean_rating(door))
new_door = update2(door, "props", "FireRating", clean_text)
print(new_door["props"])
print(door["props"])
print(new_door["tag"] is door["tag"], new_door is door)
