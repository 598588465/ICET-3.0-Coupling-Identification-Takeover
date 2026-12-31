"""Recalculate only aggregate results and compare against the published values."""
from argparse import ArgumentParser
import os
from pathlib import Path
from verify import check, compare, HERE


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, required=True, help="Private cache outside the repository")
    parser.add_argument("--offline", action="store_true", help="Fail if any required input is missing")
    parser.add_argument("--motion-only", action="store_true", help="Only retrieve the 46 kB workbook")
    args = parser.parse_args()
    cache = args.cache.expanduser().resolve()
    if cache.is_relative_to(HERE.parent.parent):
        parser.error("Choose a private cache outside this repository.")
    reference = check()
    for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
        os.environ[key] = "1"
    import sources
    import motion
    result = motion.run(sources.workbook(cache, args.offline))
    compare(result, reference["motion"])
    print("PASS: Helfrich et al. workbook, paired contrasts, correlation and prediction")
    if args.motion_only:
        return
    import blink
    extra = blink.run(cache, args.offline)
    compare(dict(motion=result, **extra), reference)
    print("PASS: all published contrasts and audit counts match recomputation")


if __name__ == "__main__":
    main()
