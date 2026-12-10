"""The engine: runs whatever rules are registered, survives bad ones."""


def run(rules, elements, select=lambda meta: True):
    results = []
    for meta in sorted(rules.values(), key=lambda m: m["id"]):
        if not select(meta):
            continue
        for el in elements:
            if el["kind"] != meta["applies_to"]:
                continue
            try:
                message = meta["check"](el)
                severity = meta["severity"]
            except Exception as error:  # one rule must not stop the run
                message = f"{type(error).__name__}: {error}"
                severity = "crash"
            if message:
                results.append(
                    (meta["id"], el["id"], severity, message)
                )
    return results
