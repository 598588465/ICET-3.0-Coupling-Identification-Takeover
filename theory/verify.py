"""Check the ICET supplement locally. No network, downloads or writes to the record."""
import argparse
import csv
import hashlib
import math
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
MODEL = HERE / "tolerance"


def require(ok, description):
    if not ok:
        raise ValueError(description)


def verify_files():
    seen = set()
    for line in (HERE / "SHA256SUMS").read_text(encoding="utf8").splitlines():
        expected, name = line.split("  ", 1)
        src = (HERE / name).resolve()
        require(src.is_relative_to(HERE) and name not in seen, name)
        require(hashlib.sha256(src.read_bytes()).hexdigest() == expected, name)
        seen.add(name)
    for doc in HERE.rglob("*.md"):
        for link in re.findall(r"\]\(([^)\s]+)\)", doc.read_text(encoding="utf8")):
            if link.startswith(("https://", "http://", "#")):
                continue
            p = (doc.parent / link.split("#")[0]).resolve()
            require(p.is_relative_to(HERE.parent) and p.is_file(), str(p))
    print("PASS: SHA-256 for", len(seen), "files and local Markdown links", flush=True)


def read(file):
    with file.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def table_checks():
    roots = read(MODEL / "tolerance.csv")
    curves = read(MODEL / "curves.csv")
    require(len(roots) == 90 and len(curves) == 18030, "Model table size")
    axes = ("readout", "b", "sigma")
    for rows, kind in ((roots, "target"), (curves, "d")):
        require(len({tuple(r[k] for k in (*axes, kind)) for r in rows}) == len(rows), kind)
    hit = [r for r in roots if r["status"] == "crossing"]
    require(len(hit) == 60, "Number of thresholds")
    for r in roots:
        ok = float(r["Q0"]) >= float(r["target"])
        require(r["status"] == ("crossing" if ok else "unattainable"), "Status")
        require(bool(r["d_star"]) == ok and int(r["MC_n"]) == (150000 if ok else 0), "Crossing")
    require(max(float(r["abs_error_ode"]) for r in hit) < 3.7e-13, "Root precision")
    errors = []
    for r in curves:
        x, y = float(r["Q"]), float(r["Q_ode"])
        require(-1e-13 <= x <= 1 + 1e-13 and -1e-13 <= y <= 1 + 1e-13, "Range")
        require(math.isclose(abs(x-y), float(r["abs_error_ode"]), abs_tol=1e-16), "Grid error")
        errors.append(abs(x-y))
    require(max(errors) < 4.1e-13, "Grid precision")
    print("PASS: 60 crossings, 30 unattainable, 18030 grid values. Max error", max(errors), flush=True)


def timing():
    """Compare unit-step recurrence with the integral of the exponential kernel."""
    k, r, sigma = 3., .25, .15
    rho = math.exp(-k)
    sd = sigma * math.sqrt((1-math.exp(-4*k))/(2*k))
    scores = []
    for i in (0, 1):
        m = 0.
        for j in (0, 1):
            m = m*rho + (.8 if i == j else 0.) * (1-rho)/k
        integral = .8 * (math.exp(-k*(1-i)) - math.exp(-k*(2-i))) / k
        require(math.isclose(m, integral, abs_tol=1e-15), "Pulse integral")
        width = math.sqrt(2)*sd
        scores.append(.5*(math.erf((r-m)/width)+math.erf((r+m)/width)))
    require([round(p, 6) for p in scores] == [0.999938, 0.477926], "Timing example")
    print("PASS: terminal probabilities under early/late conflict", scores, flush=True)


def execute(src):
    env = dict(os.environ, PYTHONIOENCODING="utf-8", OPENBLAS_NUM_THREADS="1",
               MKL_NUM_THREADS="1", OMP_NUM_THREADS="1")
    subprocess.run([sys.executable, "-B", str(src)], cwd=src.parent, check=True, env=env)


def equivalent(a, b):
    if a == b:
        return True
    try:
        return math.isclose(float(a), float(b), rel_tol=1e-9, abs_tol=1e-11)
    except ValueError:
        return False


def recompute():
    with tempfile.TemporaryDirectory(prefix="icet-") as path:
        scratch = Path(path)
        for name in ("tolerance.py", "threshold_view.py"):
            shutil.copyfile(MODEL / name, scratch / name)
            execute(scratch / name)
        for name in ("curves.csv", "tolerance.csv"):
            old, new = read(MODEL / name), read(scratch / name)
            require(len(old) == len(new), name)
            for i, (a, b) in enumerate(zip(old, new), 2):
                require(a.keys() == b.keys() and all(equivalent(a[k], b[k]) for k in a),
                        f"{name} row {i}")
        view = "分叉容限.html"
        require((scratch / view).stat().st_size > 50000, "Offline figure generation")
        print("PASS: regenerated tables, numerical agreement and offline figure generation")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run Python without -O")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--recompute", action="store_true", help="Also rerun model with NumPy/SciPy")
    args = parser.parse_args()
    verify_files()
    table_checks()
    timing()
    for step in ("competition/demo.py", "validation/proxy_scores.py", "evidence/verify.py"):
        execute(HERE / step)
    if args.recompute:
        recompute()
