"""Independent synthetic checks of the two-task bounds in bounds.py.

Run with python -B recheck_bounds.py. Only a JSON summary is printed.
The alternative LP keeps the common curve and both latent curves explicit.
It also accepts simultaneous probability intervals. No participant data.
"""
import sys
sys.dont_write_bytecode = True

from fractions import Fraction as Fr
from itertools import product
import json
from math import isclose

import numpy as np
from scipy.optimize import linprog

import bounds as candidate


SEED = 176321
TOL = 2e-8


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def point_box(a, b):
    return [(x, x) for x in (*a, *b)]


def explicit_lp(intervals):
    """Minimize xi over report channels, latent curves, and common F.

    Each channel has independent nonnegative u=f/lambda and
    v=(1-f-lambda)/lambda. Thus p=(T+u)/(1+u+v), with no need for
    an arbitrary positive cutoff on lambda. For l <= p <= h, require
    l*(1+u+v) <= T+u <= h*(1+u+v). Keep |T-F| <= xi for each task.
    """
    observed = np.asarray(intervals, dtype=float)
    n = len(observed)//2
    require(n > 0 and observed.shape == (2*n, 2), "two matched tasks required")
    require(np.all((0 <= observed) & (observed <= 1))
            and np.all(observed[:, 0] <= observed[:, 1]), "invalid interval")
    # (uA,vA,uB,vB, TA[0:n], TB[0:n], F[0:n], xi)
    dim = 4 + 3*n + 1
    basis = np.eye(dim)
    xi = basis[-1]
    rows, upper = [], []
    for j, (lo, hi) in enumerate(observed):
        g, i = divmod(j, n)
        u, v = basis[2*g:2*g+2]
        latent, common = basis[4+j], basis[4+2*n+i]
        rows.extend([lo*(u+v)-latent-u, latent+u-hi*(u+v),
                     latent-common-xi, common-latent-xi])
        upper.extend([-lo, hi, 0., 0.])
    res = linprog(xi, A_ub=rows, b_ub=upper,
                  bounds=[(0, None)]*4 + [(0, 1)]*(3*n) + [(0, .5)],
                  method="highs-ipm",
                  options={"primal_feasibility_tolerance": 1e-9,
                           "dual_feasibility_tolerance": 1e-9,
                           "ipm_optimality_tolerance": 1e-10})
    require(res.success, f"explicit LP failed: {res.message}")
    x = res.x
    latent = x[4:4+2*n].reshape(2, n)
    common = x[4+2*n:-1]
    # Check the witness in the original probability coordinates.
    u, v = x[:4].reshape(2, 2).T
    lam = 1/(1+u+v)
    f = u*lam
    p = (f[:, None] + lam[:, None]*latent).ravel()
    require(np.all((lam > 0) & (lam <= 1+TOL)) and np.all(f >= -TOL)
            and np.all(f+lam <= 1+TOL), "invalid report channel")
    require(np.all((x[4:-1] >= -TOL) & (x[4:-1] <= 1+TOL)), "invalid latent")
    require(np.all(observed[:, 0]-TOL <= p) and np.all(p <= observed[:, 1]+TOL),
            "reconstructed report is outside its interval")
    require(isclose(np.max(np.abs(latent-common)), res.fun, abs_tol=TOL),
            "witness discrepancy differs from objective")
    return float(res.fun)


def area(a, b):
    """Oriented double area by cyclic products, in point order 0,t,1."""
    return sum(a[i]*b[(i+1) % 3] - a[(i+1) % 3]*b[i] for i in range(3))


def interval_check(rect):
    """Optimize B analytically for each of eight A corners, in rational arithmetic."""
    limits = []
    for a0, at, a1 in product(*rect[:3]):
        coeff = (a1-at, a0-a1, at-a0)
        terms = [(w*lo, w*hi) for w, (lo, hi) in zip(coeff, rect[3:])]
        limits.append((sum(map(min, terms)), sum(map(max, terms))))
    low, high = min(x for x, _ in limits), max(x for _, x in limits)
    # Compare the signed extrema to a separate exhaustive corner calculation.
    vals = [candidate.det(p[:3], p[3:]) for p in product(*rect)]
    require((low, high) == (min(vals), max(vals)), "signed determinant extrema")

    def max_range(intervals):
        # The maximum and minimum must be at distinct point indices.
        return max(x[1]-y[0] for i, x in enumerate(intervals)
                   for j, y in enumerate(intervals) if i != j)

    scale = min(max_range(rect[:3]), max_range(rect[3:]))
    bound = max(Fr(0), low, -high)/(4*scale) if scale else Fr(0)
    require(candidate.box(rect) == bound, "conservative interval bound mismatch")
    return low, high, bound


def verify():
    a = [Fr(1, 5), Fr(1, 2), Fr(4, 5)]
    b = [Fr(3, 10), Fr(13, 20), Fr(7, 10)]
    ramp = [Fr(0), Fr(1, 2), Fr(1)]
    cases = [
        ("attained", a, b, Fr(9, 160)),
        ("swapped_tasks", b, a, Fr(9, 160)),
        ("positive_affine", ramp, a, Fr(0)),
        ("opposite_order", a, a[::-1], Fr(3, 10)),
        ("opposite_full_range", ramp, ramp[::-1], Fr(1, 2)),
        ("strict_bound", ramp, [Fr(0), Fr(3, 10), Fr(2, 5)], Fr(1, 14)),
        ("one_constant", a, [Fr(1, 2)]*3, Fr(3, 20)),
        ("opposite_constants", [Fr(0)]*3, [Fr(1)]*3, Fr(1, 2)),
    ]
    require(area(a, b) == Fr(-9, 100), "area orientation")
    examples = {}
    for name, x, y, truth in cases:
        rect = point_box(x, y)
        lo, hi, bound = interval_check(rect)
        require(lo == hi == area(x, y), name)
        require(bound <= truth, name)
        for value in [candidate.optimum(x, y), explicit_lp(rect)]:
            require(abs(value-float(truth)) < TOL, name)
        examples[name] = {"L": str(lo), "bound": str(bound), "minimum_xi": str(truth)}
    require(examples["attained"]["bound"] == "9/160", "sharp example")
    require(examples["strict_bound"]["bound"] == "1/16", "non-sharp example")

    # The signed range contains zero even though no corner gives zero.
    crossing = point_box(ramp, ramp)
    crossing[4] = (Fr(2, 5), Fr(3, 5))
    require(interval_check(crossing) == (-Fr(1, 10), Fr(1, 10), 0), "sign change")
    require(explicit_lp(crossing) < TOL, "interior feasible agreement")

    # The minimum of the ratio need not occur at a corner.
    x, y = [Fr(0), Fr(1, 5), Fr(3, 5)], [Fr(1, 5), Fr(0), Fr(3, 5)]
    rect = point_box(x, y)
    rect[2] = (Fr(1, 2), Fr(7, 10))
    _, _, safe = interval_check(rect)
    interior = candidate.box(point_box(x, y))
    corners = [candidate.box(point_box(x[:2]+[z], y)) for z in rect[2]]
    require(safe == Fr(3, 40) < interior == Fr(1, 12) < min(corners), "ratio pitfall")

    rng = np.random.default_rng(SEED)
    gap = 0.
    n_fixed = 0
    n_boxes = 0
    for n, reps in [(1, 5), (2, 8), (3, 96), (4, 12), (7, 10), (12, 5)]:
        for _ in range(reps):
            nums = rng.integers(0, 101, 2*n)
            p = [Fr(int(v), 100) for v in nums]
            x, y = p[:n], p[n:]
            opt = explicit_lp(point_box(x, y))
            reduced = candidate.optimum(x, y)
            gap = max(gap, abs(opt-reduced))
            require(abs(opt-reduced) < TOL, "two LP formulations disagree")
            n_fixed += 1
            if n != 3:
                continue
            spans = rng.integers(0, 9, (6, 2))
            rect = [(Fr(max(0, int(z-l)), 100), Fr(min(100, int(z+h)), 100))
                    for z, (l, h) in zip(nums, spans)]
            low, high, bound = interval_check(rect)
            require(low <= area(x, y) <= high, "interior L outside corner limits")
            relaxed = explicit_lp(rect)
            require(float(bound) <= relaxed+TOL and relaxed <= opt+TOL,
                    "box bound, interval optimum, and point optimum inconsistent")
            n_boxes += 1
    return dict(status="PASS", synthetic_only=True, examples=examples, seed=SEED,
                random_fixed_LP_comparisons=n_fixed, random_interval_checks=n_boxes,
                largest_absolute_LP_gap=gap, comparison_tolerance=TOL)


if __name__ == "__main__":
    print(json.dumps(verify(), indent=2))
