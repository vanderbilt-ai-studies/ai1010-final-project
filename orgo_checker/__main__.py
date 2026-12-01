"""Run the checker on a case file.

    python -m orgo_checker [--checks deterministic|full] tests/cases/T1.yaml

Only the student-input fields of the case (starting materials, conditions,
initial species, steps) are passed to the checker; the expected verdict and
the reference mechanism are never read. Prints the report as JSON.
"""
import argparse
import json
import sys

import yaml

from .deterministic import check_mechanism


def student_input(case):
    return {
        "starting_materials": list(case.get("starting_materials", [])),
        "conditions": case.get("conditions", ""),
        "initial_species": case["initial_species"],
        "steps": [{"n": s["n"], "arrows": s["arrows"], "species": s["species"]} for s in case["steps"]],
    }


def main(argv):
    ap = argparse.ArgumentParser(prog="python -m orgo_checker")
    ap.add_argument("--checks", choices=["deterministic", "full"], default="deterministic")
    ap.add_argument("case")
    args = ap.parse_args(argv)
    with open(args.case) as f:
        inp = student_input(yaml.safe_load(f))
    if args.checks == "deterministic":
        report = check_mechanism(inp["initial_species"], inp["steps"])
    else:
        print("full checks are not built yet", file=sys.stderr)
        return 2
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
