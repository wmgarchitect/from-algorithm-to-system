"""Chapter 2.19 task: fabrication hours from similar panels."""

from typing import Any

FEATURES = ["area", "openings", "curved"]
Panel = dict[str, Any]  # the features, and "hours" for finished panels


def estimate_hours(done: list[Panel], panel: Panel, k: int) -> float:
    """Mean hours of the k finished panels nearest to panel.

    Each feature is scaled by min-max over done only (a feature with
    no spread is ignored); distance is Euclidean; ties go to the panel
    listed first. k < 1 or k > len(done) raises ValueError.
    """
    raise NotImplementedError("Chapter 2.19 task")


def loo_error(done: list[Panel], k: int) -> float:
    """Mean absolute error when each panel in turn is estimated from
    all the others, as if it were new. k must leave enough panels."""
    raise NotImplementedError("Chapter 2.19 task")
