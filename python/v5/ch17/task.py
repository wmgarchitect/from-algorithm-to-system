"""Chapter 5.17 task: lacing for any number of inputs.

Reproduce how a node combines its inputs. An input that is not a
list is treated as a list of one item. Plain Python; do not import
this chapter's lacing.py or hardware.py.
"""


def lace(mode, f, *inputs):
    """Apply f to the inputs combined by `mode`.
    "shortest": by position, as many results as the shortest input.
    "longest": by position, as many as the longest; an input that
        runs out repeats its last item; if any input is empty the
        result is [].
    "cross": every combination, as nested lists: one list for each
        item of the first input, in each of them one list for each
        item of the second, and so on; the innermost lists hold the
        results for the items of the last input. So for two inputs
        result[i][j] == f(a[i], b[j]).
    Any other mode raises ValueError."""
    raise NotImplementedError("Chapter 5.17 task")


def flatten(nested) -> list:
    """All the items of a list of lists of any depth, in order."""
    raise NotImplementedError("Chapter 5.17 task")


def pair_by_key(items, table, key):
    """(pairs, missing, unused): pairs is [(item, table[key(item)])]
    for the items whose key is in the table, in the order of items;
    missing is the items whose key is not; unused is the sorted keys
    of the table that no item has."""
    raise NotImplementedError("Chapter 5.17 task")
