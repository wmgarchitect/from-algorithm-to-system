"""Chapter 4.19 task: how Grasshopper calls a script component.

A tree is a dict from a path (a tuple of ints) to a list of values.
inputs is a list of trees and access a list of the same length, each
"item", "list" or "tree". fn takes one argument per input, in order.
Inputs are never changed. You may use longest_list from gh.py.
"""


def run(fn, inputs, access):
    """Call fn as Grasshopper would; return (output tree, calls).

    - A tree input is passed whole, as the dict, to every call.
    - The other inputs are matched branch by branch: branches taken
      in sorted path order, and an input with fewer branches repeats
      its last one. The output path is that of the matched branch of
      the input with the most branches (the first one on a tie).
    - Within one matching, item inputs are matched item by item by
      longest list; list inputs pass their whole branch to every
      call. With no item inputs there is one call per matching. If
      any of the matched branches is empty there is no call, but the
      output branch still exists, empty.
    - Each call's result is appended to the output branch.
    - When every input is a tree input there is one call, and its
      result goes to path (0,). When a non-tree input has no
      branches at all there are no calls and the output is empty.
    Raise ValueError when there are no inputs, when inputs and access
    differ in length, or when an access is not one of the three."""
    raise NotImplementedError("Chapter 4.19 task")
