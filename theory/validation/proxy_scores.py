"""Audit the public aggregate table or recompute it from existing held-out predictions.
No subject-level files are distributed. Independent of the threshold model.
"""
import argparse
import csv
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "proxy_scores.csv"
MAIN = ("umn", "drew", "rohe", "audio", "erp")
EXTRA = ("pre", "later", "earlier", "rival")
FIELDS = ("dataset", "people", "windows", "brier_C", "brier_N", "brier_full",
          "acc_C", "acc_N", "acc_full", "gain", "q005", "q025", "q975", "q995")
BOOT = 10_000
SEED = 8917


def score(path):
    import numpy as np
    with path.open(encoding="utf-8-sig") as stream:
        rec = list(csv.DictReader(stream))
    # The internal 'B1' probability column refers to the full model.
    pid = np.array([int(row["person"]) for row in rec])
    y = np.array([int(row["Y"]) for row in rec])
    p = np.array([[float(row[k]) for k in ("C", "N", "B1")] for row in rec])
    if not (np.isin(y, [0, 1]).all() and ((p >= 0) & (p <= 1)).all()):
        raise ValueError("Expected binary outcomes and probabilities in [0,1]")
    people = np.unique(pid)
    loss = (p-y[:, None])**2
    correct = (p >= .5) == y[:, None]
    scores = np.array([loss[pid == i].mean(axis=0) for i in people])
    acc = np.array([correct[pid == i].mean(axis=0) for i in people])
    delta = scores[:, 1]-scores[:, 2]
    ix = np.random.default_rng(SEED).integers(len(delta), size=(BOOT, len(delta)))
    qs = np.quantile(delta[ix].mean(axis=1), [.005, .025, .975, .995])
    return [len(people), len(rec), *scores.mean(axis=0), *acc.mean(axis=0), delta.mean(), *qs]


def rebuild(folder, target):
    # Compute first so an incomplete private cache cannot truncate any table.
    rows = [[k, *score(folder / (k+"_probs.csv"))] for k in MAIN+EXTRA]
    with target.open("w", encoding="utf-8", newline="") as stream:
        w = csv.writer(stream, lineterminator="\n")
        w.writerow(FIELDS)
        w.writerows(rows)


def verify(target=OUT):
    with target.open(encoding="utf-8-sig") as stream:
        rows = list(csv.DictReader(stream))
    if tuple(r["dataset"] for r in rows) != MAIN + EXTRA or tuple(rows[0]) != FIELDS:
        raise ValueError("Incorrect endpoint list or field order")
    for r in rows:
        v = {key: float(r[key]) for key in FIELDS[1:]}
        if not all(map(math.isfinite, v.values())) or not 0 < v["people"] <= v["windows"]:
            raise ValueError(r["dataset"])
        if not all(0 <= v[k] <= 1 for k in FIELDS[3:9]):
            raise ValueError("Out of range")
        if not math.isclose(v["brier_N"]-v["brier_full"], v["gain"], abs_tol=1e-12):
            raise ValueError("Brier gain sign or scale error")
        if not v["q005"] <= v["q025"] <= v["q975"] <= v["q995"]:
            raise ValueError("Incorrect quantile order")
    main = rows[:len(MAIN)]
    print("Primary tasks:", len(main), "positive gains:", sum(float(r["gain"]) > 0 for r in main),
          "99% upper limits below .001:", sum(float(r["q995"]) < .001 for r in main))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--predictions-dir", type=Path)
    parser.add_argument("--out", type=Path, default=OUT)
    args = parser.parse_args()
    if args.predictions_dir:
        rebuild(args.predictions_dir, args.out)
    verify(args.out)
