"""Check arithmetic in published group-level results using only the standard library."""
import json
from pathlib import Path
from math import isclose, isfinite

HERE = Path(__file__).resolve().parent


def holm(ps):
    order = sorted(range(len(ps)), key=ps.__getitem__)
    adjusted = [0.] * len(ps)
    worst = 0.
    for i, index in enumerate(order):
        worst = max(worst, ps[index] * (len(ps) - i))
        adjusted[index] = min(1., worst)
    return adjusted


def compare(observed, reference, path="summary"):
    if isinstance(reference, dict):
        assert observed.keys() == reference.keys(), path
        for key, expected in reference.items():
            compare(observed[key], expected, path + "." + key)
    elif isinstance(reference, list):
        assert len(observed) == len(reference), path
        for i, expected in enumerate(reference):
            compare(observed[i], expected, f"{path}[{i}]")
    else:
        assert isfinite(observed) and isclose(observed, reference, abs_tol=1e-8), (path, observed, reference)


def check():
    if not __debug__:
        raise RuntimeError("Use Python without -O")
    ref = json.loads((HERE / "aggregates.json").read_text(encoding="utf8"))
    m = ref["motion"]
    assert m["n"] == 14
    for k in ("coherence", "motionratio"):
        for period in ("during", "sham", "dayadjusted"):
            r = m[k + "_" + period]
            compare(r["inphase"] - r["anti"], r["average"])
            assert 0 <= r["p_exact"] <= 1 and r["boot_low"] < r["boot_high"]
        compare(m[k + "_during"]["average"] - m[k + "_sham"]["average"],
                m[k + "_dayadjusted"]["average"])
    primary = [m[k + "_during"]["p_exact"] for k in ("coherence", "motionratio")]
    compare(holm(primary + [m["during"]["p_perm"]]), m["holm"])
    for period in ("during", "dayadjusted"):
        r = m[period]
        compare(1 - (r["loo_with_eeg_rmse"] / r["loo_mean_rmse"]) ** 2, r["loo_skill"])
    a = ref["audit"]
    assert (a["available_people"], a["participants"]) == (40, 12)
    assert sum(a["counts"].values()) == a["paired_answers"] <= a["nominal_streams"]
    assert a["paired_windows"] <= a["participants"] * 40 and a["lag_mismatch"] == 0
    for group in ("behavior", "eeg"):
        for r in ref[group].values():
            compare((r["anodalpost"] - r["anodalpre"]) - (r["cathodalpost"] - r["cathodalpre"]), r["effect"])
            assert r["lo"] < r["hi"]
    b = ref["behavior"]
    for field in ("anodalpre", "anodalpost", "cathodalpre", "cathodalpost", "effect"):
        compare((b["short"][field] + b["long"][field]) / 2, b["equal"][field])
        compare(sum(b[k][field]*b[k]["people"] for k in ("anodal", "cathodal")) / 40, b["short"][field])
    print("PASS: group contrasts, sample counts, Holm adjustment and prediction skill")
    return ref


if __name__ == "__main__":
    check()
