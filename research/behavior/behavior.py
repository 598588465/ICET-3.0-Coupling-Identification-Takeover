"""Exploratory transport of the ICET B1 observer to human tapping, not EEG."""
from pathlib import Path
from hashlib import sha256
import io
import csv
import math

import numpy as np
import requests
from scipy.io import loadmat
from scipy.stats import hypergeom

BASE = Path(__file__).resolve().parent
ZEN = "https://zenodo.org/api/records/20492602/files/tapping_processed.mat/content"
GIT = ("https://raw.githubusercontent.com/mattiaRosso92/"
       "2021_Modality-specific_attractor_dynamics-/main/Dataset_S1.mat")
SHA26 = "1b0fa515c43550dcdbd6cb383937344d3147ab89cdbd0e95ec7889faceb1c9e4"
SHA21 = "83d89edfa692098451f5e63ce58a93a8dd854f6da421c0341fc612cfc2f835c2"
PERIOD = 39000
TIMES = np.arange(PERIOD, PERIOD * 9)
POS = np.minimum(np.arange(PERIOD), PERIOD - np.arange(PERIOD))
MASKS = [POS < PERIOD/4, POS >= PERIOD/4, POS < PERIOD/8, POS >= 3*PERIOD/8]


def read(url, size, digest):
    """Cache only in memory. Do not download the remaining two large MAT arrays."""
    for attempt in range(3):
        try:
            with requests.get(url, headers={"Range": f"bytes=0-{size-1}"},
                              stream=True, timeout=35) as response:
                response.raise_for_status()
                if url == ZEN and response.status_code != 206:
                    raise ValueError("Range request not honored")
                data = response.content
            if len(data) != size or sha256(data).hexdigest() != digest:
                raise ValueError("Source data size or checksum mismatch")
            return loadmat(io.BytesIO(data), squeeze_me=True, struct_as_record=False)
        except (requests.RequestException, ValueError):
            if attempt == 2:
                raise


def sign(onsets):
    x = np.asarray(onsets, dtype=np.int64).reshape(-1)
    if x.size < 2 or x[0] > TIMES[0] or x[-1] < TIMES[-1] or np.any(np.diff(x) < 0):
        raise ValueError("missing coverage or reversed timestamps")
    # Exact repeats advance phase by one full turn in zero time. They have no
    # effect on the binary phase sign on any positive-duration interval.
    x = np.unique(x)
    # No extrapolation. Each observed intertap interval is a full phase cycle.
    i = np.searchsorted(x, TIMES, side="right") - 1
    i = np.minimum(i, len(x)-2)
    return (2 * TIMES - x[i] - x[i+1]) < 0


def covered(pairs):
    """Post-audit sensitivity. No gap of at least a half cycle touching the window."""
    def ok(series):
        t = np.asarray(series, dtype=np.int64).reshape(-1)
        assert t[0] <= TIMES[0] and t[-1] > TIMES[-1]
        overlap = (t[:-1] <= TIMES[-1]) & (t[1:] > TIMES[0])
        return not np.any(np.diff(t)[overlap] >= PERIOD//2)
    return np.array([all(ok(s) for pair in row for s in pair) for row in pairs])


def counts(pairs):
    result = []
    for row, pair in enumerate(pairs, start=1):
        try:
            arr = []
            for left, right in pair:
                dif = (sign(left) != sign(right)).reshape(8, PERIOD)
                arr.append([dif[:, mask].sum(axis=1) for mask in MASKS])
            result.append(arr)
        except ValueError as why:
            print("excluded dyad row", row, str(why))
    return np.asarray(result)  # dyad, condition, phase bin, cycle


def distribution(a, group, k):
    # Conditional count of mismatches in k draws without replacement.
    m = int(MASKS[group].sum())
    pmf = hypergeom.pmf(np.arange(k+1), m, a[:, :, group, :, None], k)
    assert np.max(np.abs(pmf.sum(axis=-1)-1)) < 1e-9
    return pmf.mean(axis=-2)


def auc(pmf, weak, strong):
    x, y = pmf[:, weak], pmf[:, strong]
    return np.sum(x*(np.cumsum(y, axis=-1)-.5*y), axis=-1)


def check():
    # Independent combinatorial check of one count distribution and tie handling.
    d = np.array([math.comb(8, i)*math.comb(12, 5-i)/math.comb(20, 5)
                  for i in range(6)])
    assert np.allclose(hypergeom.pmf(np.arange(6), 20, 8, 5), d)
    toy = np.array([[d, d], [np.eye(6)[5], np.eye(6)[0]]])
    assert np.allclose(auc(toy, 0, 1), [.5, 1.])
    assert np.allclose(auc(toy, 1, 0), [.5, 0.])


def direct_main(a):
    """Keep exact repeats, bracket samples on the right, and use integer counts."""
    def flags(x):
        x = x.astype(np.int64)
        i = np.searchsorted(x, TIMES, side="right")
        return TIMES-x[i-1] < x[i]-TIMES

    def pmf(values):
        m, h = len(values), int(values.sum())
        return [math.comb(h, j)*math.comb(m-h, 5-j)/math.comb(m, 5) for j in range(6)]

    def win(weak, strong):
        return sum((1 if i > j else .5 if i == j else 0)*p*q
                   for i, p in enumerate(weak) for j, q in enumerate(strong))

    result = []
    for row1, row2 in zip(a["onset_sub1"], a["onset_sub2"]):
        mm = [(flags(x)^flags(y)).reshape(8, PERIOD) for x, y in zip(row1, row2)]
        pair = []
        for mask in MASKS[:2]:
            p = [np.mean([pmf(cycle[mask]) for cycle in cond], axis=0) for cond in mm]
            pair.append((win(p[1], p[2])+win(p[3], p[0]))/2)
        result.append(pair)
    return np.array(result)


def summarize(study, name, k, narrow, values):
    # One equally weighted observation per dyad. Resample intact dyads.
    data = np.column_stack([values, values[:, 1]-values[:, 0]])
    rng = np.random.default_rng(20261231)
    idx = rng.integers(len(data), size=(20000, len(data)))
    boot = np.mean(data[idx], axis=1)
    lo, hi = np.percentile(boot, (2.5, 97.5), axis=0)
    row = dict(study=study, comparison=name, k=k, bins="narrow" if narrow else "wide",
               dyads=len(data))
    for j, key in enumerate(("low_auc", "high_auc", "gain")):
        row[key] = round(data[:, j].mean(), 7)
        row[key+"_lo"] = round(lo[j], 7)
        row[key+"_hi"] = round(hi[j], 7)
    row["positive_dyads"] = int((data[:, 2] > 0).sum())
    return row


def run():
    if not __debug__:
        raise RuntimeError("Run without -O")
    check()
    a = read(ZEN, 681674, SHA26)
    assert a["onset_sub1"].shape == a["onset_sub2"].shape == (20, 4)
    repeats = np.array([np.sum(np.diff(np.asarray(x, dtype=np.int64)) == 0)
                        for key in ["onset_sub1", "onset_sub2"] for x in a[key].flat])
    print("Repeated timestamps:", repeats.sum(), "across", (repeats > 0).sum(), "series")
    raw = [list(zip(x, y)) for x, y in zip(a["onset_sub1"], a["onset_sub2"])]
    good = covered(raw)
    assert good.sum() == 19
    main = counts(raw)
    b = read(GIT, 216500, SHA21)["onsets_debounced"]
    assert len(b) == 14
    other = [list(zip(x.sub1, x.sub2)) for x in b]
    assert covered(other).all()
    extra = counts(other)
    assert len(main) == 20 and len(extra) == 14
    rows = []
    for study, arr, pairs in [
        ("2026-covered", main[good], [("1P", 1, 2), ("2P", 3, 0)]),
        ("2026", main, [("1P", 1, 2), ("2P", 3, 0)]),
        ("2021", extra, [("visual", 1, 0), ("auditory", 3, 2)])
    ]:
        for k, narrow in [(5, False), (1, False), (20, False), (5, True)]:
            pmfs = [distribution(arr, g, k) for g in ([2, 3] if narrow else [0, 1])]
            by_context = []
            for label, weak, strong in pairs:
                values = np.column_stack([auc(p, weak, strong) for p in pmfs])
                reverse = np.column_stack([auc(p, strong, weak) for p in pmfs])
                assert np.allclose(values + reverse, 1, rtol=0., atol=1e-9)
                by_context.append(values)
                if study == "2021" or (k == 5 and not narrow):
                    rows.append(summarize(study, label, k, narrow, values))
            if study.startswith("2026"):
                pooled = np.mean(by_context, axis=0)
                if k == 5 and not narrow:
                    err = np.max(np.abs(pooled-(direct_main(a)[good] if study.endswith("covered") else direct_main(a))))
                    assert err < 1e-9
                    print("Max discrepancy vs direct combinatorial method", err)
                rows.append(summarize(study, "pooled", k, narrow, pooled))
    with (BASE/"group.csv").open("w", encoding="utf-8", newline="") as f:
        out = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        out.writeheader()
        out.writerows(rows)
    print("PASS", len(rows), "group summaries")
    for row in rows:
        print(*row.values())


if __name__ == "__main__":
    run()
