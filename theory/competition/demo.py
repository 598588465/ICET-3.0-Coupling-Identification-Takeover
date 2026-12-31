"""Finite counterexamples for shared action, historical readout and private state."""
import argparse
import csv
import io
from itertools import product
from pathlib import Path

MODES = ("separate", "hidden", "last_input", "overwritten", "reset")
OUT = Path(__file__).with_name("controls.csv")
FIELDS = ("mode", "step", "cases", "same_public_history_as_hidden",
          "shared_action", "old_bit_readable", "B0_to_public_actions",
          "B0_to_B", "A0_to_B", "current_v_to_B")


def run(mode, a, b, memory, stream):
    """Return observed joint action, read-only historical bit, and audit-only state."""
    if mode not in MODES:
        raise ValueError(mode)
    trace = []
    for u, v in stream:
        a ^= u
        if mode in ("separate", "hidden"):
            b ^= v
        elif mode == "last_input":
            b = v
        elif mode == "overwritten":
            b = a
        else:
            b = 0
        shown = b if mode in ("separate", "overwritten") else a
        trace.append(((a, shown), memory, b))
    return trace


def calculate(steps=4):
    rows = []
    cases = 8 * 4**steps
    streams = list(product(list(product((0, 1), repeat=2)), repeat=steps))
    for mode in MODES:
        counts = [[0]*7 for _ in range(steps)]
        for a, b, old in product((0, 1), repeat=3):
            for s in streams:
                base = run(mode, a, b, old, s)
                ref = run("hidden", a, b, old, s)
                change_b = run(mode, a, 1-b, old, s)
                change_a = run(mode, 1-a, b, old, s)
                change_old = run(mode, a, b, 1-old, s)
                same_past = True
                for t, (action, recalled, private) in enumerate(base):
                    u, v = s[t]
                    flip = s[:t] + ((u, 1-v),)
                    change_v = run(mode, a, b, old, flip)[-1]
                    same_past = same_past and base[t][:2] == ref[t][:2]
                    tests = (same_past, action[0] == action[1],
                             recalled == old and change_old[t][1] == 1-old,
                             action != change_b[t][0], private != change_b[t][2],
                             private != change_a[t][2], private != change_v[2])
                    for j, test in enumerate(tests):
                        counts[t][j] += int(test)
        for t, obs in enumerate(counts, start=1):
            # Closed-form counts provide a reference independent of enumeration.
            expected = [cases, cases, cases, 0, 0, 0, 0]
            if mode == "separate":
                expected[0:2] = [cases//(2**t), cases//2]
                expected[3] = cases
            if mode in ("separate", "hidden"):
                expected[4] = cases
            if mode == "overwritten":
                expected[5] = cases
            if mode in ("separate", "hidden", "last_input"):
                expected[6] = cases
            if obs != expected:
                raise ValueError((mode, t, obs, expected))
            rows.append([mode, t, cases, *obs])
    return rows


def dump():
    s = io.StringIO(newline="")
    w = csv.writer(s, lineterminator="\n")
    w.writerow(FIELDS)
    w.writerows(calculate())
    return s.getvalue()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="Regenerate aggregate CSV")
    args = parser.parse_args()
    result = dump()
    if args.write:
        OUT.write_text(result, encoding="utf-8", newline="\n")
    if OUT.read_text(encoding="utf-8") != result:
        raise ValueError("Reported counts differ from enumeration")
    print("PASS: 5 rules x 2048 base histories x 4 steps, 7 exact checks per row")
