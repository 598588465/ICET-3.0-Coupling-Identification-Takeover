"""Independent check of the pre-stimulation sensor statistic, on001810 v1.0.0.

Usage: python recheck_sensor.py --cache DIRECTORY
No network access or individual-level output. Incomplete data are rejected unless
--partial is explicitly requested for diagnostics. Requires Python and NumPy.
"""
import argparse
import collections
import configparser
import csv
import hashlib
import json
import math
from pathlib import Path
import re
import sys

import numpy as np


VISITS = ("anodalpre", "cathodalpre")
ALL = {p + s for p in ("anodal", "cathodal") for s in ("pre", "tDCS", "post")}
MEDIAL = ("O1", "PO3", "O2", "PO4")
LATERAL = ("PO7", "P7", "PO8", "P8")
TESTS = (
    ("primary", MEDIAL, 4, True),
    ("short", MEDIAL, 2, True),
    ("long", MEDIAL, 8, True),
    ("lateral", LATERAL, 4, True),
    ("no_range_cut", MEDIAL, 4, False),
)


class AuditError(ValueError):
    """Only predefined, non-identifying diagnostic messages are allowed."""


def require(ok, reason):
    if not ok:
        raise AuditError(reason)


def cohort(folder):
    assets = json.loads((folder / "manifest.json").read_text(encoding="utf-8-sig"))
    coverage = collections.defaultdict(set)
    index = {}
    pattern = r"(sub-\d+)_ses-([A-Za-z]+)_task-attentionalblink_events\.tsv"
    for entry in assets:
        base = Path(entry["path"]).name
        if not base.startswith("sub-"):
            continue
        match = re.fullmatch(pattern, base)
        if match:
            subject, session = match.groups()
            coverage[subject].add(session)
        index[base] = entry
    ids = sorted((i for i in coverage if coverage[i] == ALL),
                 key=lambda x: int(x[4:]))
    require(len(ids) == 40, "unexpected eligible manifest count")
    return index, (ids[:12], ids[12:])


def verified_text(file, index):
    """Check complete metadata files using the original manifest hashes."""
    meta = index[file.name]
    data = file.read_bytes()
    require(len(data) == meta["size"], "metadata length")
    algo = meta["checksum_algorithm"]
    if algo == "git":
        digest = hashlib.sha1(b"blob %d\0" % len(data) + data)
    else:
        digest = hashlib.new(algo, data)
    require(digest.hexdigest() == meta["checksum"], "metadata checksum")
    return data.decode("utf-8-sig")


def read_visit(stem, folder, index, audit):
    def tsv(suffix):
        s = verified_text(folder / (stem + suffix), index)
        return list(csv.DictReader(s.splitlines(), delimiter="\t"))

    vhdr = verified_text(folder / (stem + "eeg.vhdr"), index)
    header = configparser.ConfigParser(interpolation=None)
    header.read_string(vhdr[vhdr.index("[Common Infos]"):])
    common = header["Common Infos"]
    count = int(common["NumberOfChannels"])
    require(count == 73 and common["DataFile"] == stem + "eeg.eeg"
            and common["DataFormat"] == "BINARY"
            and common["DataOrientation"] == "MULTIPLEXED"
            and header["Binary Infos"]["BinaryFormat"] == "IEEE_FLOAT_32",
            "binary layout")
    require(float(common["SamplingInterval"]) * 512 == 1e6,
            "sample interval in microseconds")
    cols = tsv("channels.tsv")
    labels = [row["name"] for row in cols]
    require(len(set(labels)) == len(labels) == count, "channel labels")
    usable = set()
    for k, row in enumerate(cols, 1):
        desc = header["Channel Infos"][f"Ch{k}"].split(",")
        name = row["name"]
        require(desc[0] == name and float(row["sampling_frequency"]) == 512,
                "channel name or rate")
        if name in MEDIAL + LATERAL:
            require(row["units"] in ("uV", "μV", "µV")
                    and row["type"].lower() == "eeg" and float(desc[2]) == 1,
                    "unexpected EEG units or gain")
            if row["status"] == "good":
                usable.add(name)
    require("Status" in labels and set(MEDIAL + LATERAL) <= set(labels),
            "missing required channel")
    data = np.memmap(folder / (stem + "eeg.eeg.prefix"), mode="r",
                     dtype="<f4").reshape(-1, count)
    status = data[:, labels.index("Status")]
    require(np.isfinite(status).all() and (status == np.floor(status)).all(),
            "nonintegral status")
    codes = status.astype(np.int64) % 65536
    starts = np.flatnonzero(np.r_[True, codes[:-1] != codes[1:]])
    raw = [(i, codes[i]) for i in starts if i == 0 or codes[i] != 61440]
    events, onsets = [], []
    for row in tsv("events.tsv"):
        if row["type"] != "STATUS":
            continue
        ix, code = int(row["sample"]) - 1, int(row["value"])
        require(abs(float(row["onset"]) * 512 - ix) < 0.01, "event clock")
        if code - 61440 in (23, 28):
            onsets.append(ix)
            if len(onsets) == 10:
                break
        events.append((ix, code))
    require(len(onsets) == 10 and min(onsets) >= 307
            and onsets[-1] == len(data), "prefix cutoff")
    # The tenth trigger itself is outside the sample file by construction.
    require(raw == events, "trigger transition mismatch")
    require([i for i, code in raw if code in (61463, 61468)] == onsets[:-1],
            "stream onset mismatch")
    audit["raw_status_checks"] += len(raw)
    audit["stream_triggers_in_signal"] += 9
    audit["tenth_onsets_from_table"] += 1
    audit["visits"] += 1
    # Slice each window independently. No temporal centering or filtering.
    return {name: np.stack([data[t-307:t-51, labels.index(name)]
                            for t in onsets]).astype(np.float64)
            for name in usable}


def score(signals, electrodes, h, trim):
    if not set(electrodes) <= signals.keys():
        return None, 0
    a, b, c, d = (signals[e] for e in electrodes)
    left, right = a - b, c - d
    use = np.ones(len(left), dtype=bool)
    for side in (left, right):
        ranges = np.ptp(side, axis=1)
        finite = np.isfinite(ranges)
        use &= finite & (ranges > 0)
        if trim and np.any(finite):
            use &= ranges <= 4 * np.median(ranges[finite])
    z = (left - right)[use]
    n = len(z)
    if n < 6:
        return None, n
    # Across-trial sample covariance at a fixed time equals the sum of
    # cross-products of all unordered trial differences divided by n(n-1).
    # This cancels the across-trial mean without subtracting any time mean.
    i, j = np.triu_indices(n, 1)
    diff = z[i] - z[j]
    m = 256 - 3*h
    x = diff[:, :m]
    y = diff[:, h:h+m] - 2*diff[:, 2*h:2*h+m] + diff[:, 3*h:]
    norm = np.sum(x*x, dtype=np.float64)
    require(np.isfinite(norm) and norm > 0, "zero starting variance")
    cross = np.sum(x*y, dtype=np.float64)
    return (cross / norm, cross / (m*n*(n-1))), n


def ci(x, reducer):
    n = len(x)
    indices = np.random.default_rng(31465).integers(n, size=(20000, n))
    simulated = reducer(x[indices], axis=1)
    return np.percentile(simulated, [2.5, 97.5]).tolist()


def summarize(results, windows, h, formal):
    n = len(results)
    report = {"h_samples": h, "h_ms": h * 1000 / 512, "n": n,
              "paired_windows": windows}
    if not n:
        return report
    k, num = np.asarray(results, dtype=np.float64).T
    negatives = int(np.count_nonzero(k < 0))
    report.update(negative=negatives, median_K=float(np.median(k)),
                  median_K_ci95=ci(k, np.median),
                  mean_numerator_uV2=float(np.mean(num)),
                  mean_numerator_ci95_uV2=ci(num, np.mean))
    if formal and n >= 20:
        # P(X >= observed negatives) for X ~ Binomial(n, 1/2).
        report["one_sided_p"] = sum(math.comb(n, k0)
                                     for k0 in range(negatives, n+1)) / 2**n
    return report


def audit_ambient(signals):
    """Exploratory spectrum for the same retained primary windows, without refitting K."""
    if not set(MEDIAL) <= signals.keys():
        return None
    a, b, c, d = (signals[e] for e in MEDIAL)
    left, right = a - b, c - d
    good = np.ones(len(left), dtype=bool)
    for side in (left, right):
        amp = np.ptp(side, axis=1)
        finite = np.isfinite(amp)
        if not finite.any():
            return None
        good &= finite & (amp > 0) & (amp <= 4*np.median(amp[finite]))
    if good.sum() < 6:
        return None
    z = (left - right)[good]
    # Each 0.5 s record has 2 Hz bin spacing. Exclude DC and double the
    # positive non-Nyquist bins for the one-sided energy (Parseval).
    powers = np.abs(np.fft.rfft(z, axis=1))**2
    powers[:, 0] = 0.
    powers[:, 1:-1] *= 2.
    require(np.isclose(np.sum(powers)/256, np.sum(np.var(z, axis=1))*256),
            "spectral energy mismatch")
    return np.ptp(z, axis=1), powers[:, 25].sum(), powers.sum()


def qc_summary(metrics):
    widths = np.concatenate([x[0] for x in metrics])
    energy50 = np.array([x[1] for x in metrics])
    total = np.array([x[2] for x in metrics])
    require(np.all(total > 0), "constant EEG contrast")
    share = energy50/total
    t = 2*math.pi*50/512
    return {
        "scope": "post hoc quality diagnostics, no changes to primary analysis",
        "n_visits": len(metrics),
        "n_windows": int(widths.size),
        "Z_window_ptp_uV_median_max": [float(np.median(widths)), float(widths.max())],
        "visits_over_half_nonDC_power_at_50Hz": int((share > 0.5).sum()),
        "visits_over_95pct_nonDC_power_at_50Hz": int((share > 0.95).sum()),
        "participants_with_visit_above_half": int((share.reshape(-1,2) > 0.5).any(1).sum()),
        "visit_fraction_50Hz_median": float(np.median(share)),
        "pooled_nonDC_power_fraction_50Hz": float(energy50.sum()/total.sum()),
        "ideal_stationary_random_phase_50Hz_K": {
            str(h): math.cos(h*t) - 2*math.cos(2*h*t) + math.cos(3*h*t)
            for h in (2, 4, 8)}
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", required=True, type=Path)
    parser.add_argument("--partial", action="store_true",
                        help="diagnostic only, omit unpaired files and suppress p")
    parser.add_argument("--qc", action="store_true",
                        help="also report post hoc 50 Hz spectral diagnostics")
    args = parser.parse_args()
    folder = args.cache
    index, groups = cohort(folder)
    audit = collections.Counter()
    output = {"diagnostic_only": args.partial, "sampling_hz": 512,
              "covariance_divisor": "n-1", "audit": audit}
    for group, ids in zip(("previous", "additional"), groups):
        paired = collections.defaultdict(list)
        windows = collections.Counter()
        qc = []
        missing = 0
        for pid in ids:
            stems = [f"{pid}_ses-{v}_task-attentionalblink_" for v in VISITS]
            if any(not (folder / (s + "eeg.eeg.prefix")).exists() for s in stems):
                missing += 1
                continue
            blocks = [read_visit(s, folder, index, audit) for s in stems]
            for key, channels, h, trim in TESTS:
                (v1, n1), (v2, n2) = [score(b, channels, h, trim) for b in blocks]
                if v1 is not None and v2 is not None:
                    paired[key].append([(u+v)/2 for u, v in zip(v1, v2)])
                    windows[key] += n1 + n2
                    if key == "primary" and args.qc:
                        qc.extend(audit_ambient(b) for b in blocks)
        output[group] = {"planned": len(ids), "missing_pairs": missing}
        if qc:
            output[group]["qc"] = qc_summary(qc)
            require(output[group]["qc"]["n_windows"] == windows["primary"],
                    "quality count mismatch")
        for key, channels, h, trim in TESTS:
            formal = (group == "additional" and key == "primary"
                      and not args.partial and missing == 0)
            output[group][key] = summarize(paired[key], windows[key], h, formal)
    if not args.partial and audit["visits"] != 80:
        raise AuditError("incomplete paired cache, use --partial for diagnostics")
    print(json.dumps(output, allow_nan=False, indent=2))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, IndexError, configparser.Error) as error:
        # Never include an individual filename, channel trace, or row in a log.
        problem = str(error) if isinstance(error, AuditError) else type(error).__name__
        print(json.dumps({"status": "failed", "check": problem}))
        sys.exit(1)
