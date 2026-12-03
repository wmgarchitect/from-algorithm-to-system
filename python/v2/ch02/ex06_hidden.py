"""One visible loop, two costs: the hidden loop inside `in`."""


def missing_tags(asked: list[int], model_tags: list[int]) -> list[int]:
    missing = []
    for tag in asked:  # m times
        if tag not in model_tags:  # a hidden loop over the list: O(n)
            missing.append(tag)
    return missing


def missing_tags_set(
    asked: list[int], model_tags: list[int]
) -> list[int]:
    present = set(model_tags)  # O(n), once
    return [tag for tag in asked if tag not in present]  # O(m)


model_tags = [1040, 1007, 1033, 1012, 1021]
asked = [1012, 1050, 1007, 999]
print(missing_tags(asked, model_tags))
print(missing_tags_set(asked, model_tags))
