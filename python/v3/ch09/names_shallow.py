"""Drawing file names, shallow: many small functions, all exposed."""


def strip_extension(name):
    return name.rsplit(".", 1)[0]


def split_fields(stem):
    return stem.split("_")


def number_field(fields):
    return fields[0]


def discipline_of(number):
    return number.split("-")[0]


def sheet_of(number):
    return int(number.split("-")[1])


def revision_field(fields):
    return fields[1]


def revision_letter(field):
    return field.replace("Rev", "").strip()


def title_field(fields):
    return fields[2]
