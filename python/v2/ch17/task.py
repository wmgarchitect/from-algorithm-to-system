"""Chapter 2.17 task: test models that run every check, cheaply."""

Models = dict[str, tuple[float, set[str]]]  # name: (seconds, rules)


def plan_models(
    rules: set[str], models: Models
) -> tuple[list[str], float, list[str]]:
    """Greedy weighted set cover.

    Repeatedly choose the model with the lowest cost per rule it
    newly covers; ties go to the alphabetically first name. Stop
    when every rule is covered or no model covers anything new.
    Return (chosen in order of choice, total seconds, sorted rules
    that no model covers). Do not modify the inputs.
    """
    raise NotImplementedError("Chapter 2.17 task")


def optimum(rules: set[str], models: Models) -> tuple[list[str], float]:
    """The cheapest set of models covering every coverable rule.

    Exhaustive; raise ValueError for more than 15 models. Return
    (sorted names, total seconds).
    """
    raise NotImplementedError("Chapter 2.17 task")
