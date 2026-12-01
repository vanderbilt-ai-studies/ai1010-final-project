"""Run the deterministic checker on a case file.

    python -m orgo_checker tests/cases/T1.yaml

Only the student-input fields of the case (initial_species, steps) are passed
to the checker; the expected verdict and reference mechanism are not.
Prints the report as JSON.
"""
import json
import sys

import yaml

from .deterministic import check_mechanism


def main(argv):
    if len(argv) != 2:
        print("usage: python -m orgo_checker <case.yaml>", file=sys.stderr)
        return 2
    with open(argv[1]) as f:
        case = yaml.safe_load(f)
    steps = [{"n": s["n"], "arrows": s["arrows"], "species": s["species"]} for s in case["steps"]]
    report = check_mechanism(case["initial_species"], steps)
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
