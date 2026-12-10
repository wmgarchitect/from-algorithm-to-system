"""Parametric surfaces, normals and curvature (chapter 4.5).

A surface is a function S(u, v) -> (x, y, z). Derivatives are taken
by central differences, so any surface function works: analytic
shapes, NURBS surfaces, or a sampled site.
"""

import math


def sub(a, b):
    return tuple(p - q for p, q in zip(a, b))


def dot(a, b) -> float:
    return sum(p * q for p, q in zip(a, b))


def cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def unit(a):
    n = math.sqrt(dot(a, a))
    return tuple(c / n for c in a)


def partials(S, u: float, v: float, h: float = 1e-4):
    """Su, Sv, Suu, Suv, Svv at (u, v), by central differences."""
    c = S(u, v)
    pu, mu = S(u + h, v), S(u - h, v)
    pv, mv = S(u, v + h), S(u, v - h)
    pp, pm = S(u + h, v + h), S(u + h, v - h)
    mp, mm = S(u - h, v + h), S(u - h, v - h)
    su = tuple((a - b) / (2 * h) for a, b in zip(pu, mu))
    sv = tuple((a - b) / (2 * h) for a, b in zip(pv, mv))
    suu = tuple((a - 2 * o + b) / h**2 for a, o, b in zip(pu, c, mu))
    svv = tuple((a - 2 * o + b) / h**2 for a, o, b in zip(pv, c, mv))
    suv = tuple(
        (a - b - d + e) / (4 * h * h)
        for a, b, d, e in zip(pp, pm, mp, mm)
    )
    return su, sv, suu, suv, svv


def normal(S, u: float, v: float):
    su, sv, *_ = partials(S, u, v)
    return unit(cross(su, sv))


def curvatures(S, u: float, v: float):
    """Gaussian K and mean H, from the two fundamental forms."""
    su, sv, suu, suv, svv = partials(S, u, v)
    n = unit(cross(su, sv))
    E, F, G = dot(su, su), dot(su, sv), dot(sv, sv)
    L, M, N = dot(suu, n), dot(suv, n), dot(svv, n)
    det = E * G - F * F
    K = (L * N - M * M) / det
    H = (E * N - 2 * F * M + G * L) / (2 * det)
    return K, H


def principal(K: float, H: float):
    """k1 >= k2 from K and H: the roots of k^2 - 2 H k + K = 0."""
    d = math.sqrt(max(H * H - K, 0.0))
    return H + d, H - d
