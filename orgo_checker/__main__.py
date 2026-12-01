"""Run the checker on one case file.

    python -m orgo_checker tests/cases/T1.yaml

Only the student-input fields of the case (starting materials, conditions,
initial species, steps) are passed to the checker; the expected verdict and
the reference mechanism are never read. Prints the report as JSON.
To run every case and compare with the expected results, use scripts/run_all.py.
"""
import json
import sys

import yaml

from .pipeline import check


def student_input(case):
    return {
        "starting_materials": list(case.get("starting_materials", [])),
        "conditions": case.get("conditions", ""),
        "initial_species": case["initial_species"],
        "steps": [{"n": s["n"], "arrows": s["arrows"], "species": s["species"]} for s in case["steps"]],
    }


def main(argv):
    if len(argv) != 1:
        print("usage: python -m orgo_checker <case.yaml>", file=sys.stderr)
        return 2
    with open(argv[0]) as f:
        report = check(student_input(yaml.safe_load(f)))
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
