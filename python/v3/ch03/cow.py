"""Copy-on-write utilities: every write returns a new value."""


def list_add(items, item):
    new_items = items.copy()
    new_items.append(item)
    return new_items


def list_set(items, index, value):
    new_items = items.copy()
    new_items[index] = value
    return new_items


def list_remove_at(items, index):
    new_items = items.copy()
    del new_items[index]
    return new_items


def dict_set(record, key, value):
    new_record = dict(record)
    new_record[key] = value
    return new_record


def dict_remove(record, key):
    new_record = dict(record)
    del new_record[key]
    return new_record
