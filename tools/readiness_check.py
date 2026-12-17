#!/usr/bin/env python3
"""Score whether a business loop is ready for an AI pilot.

Ten questions, each answered 0 (no), 1 (partial), or 2 (yes).
Dependency-free; Python 3.8+.

Usage:
    python3 tools/readiness_check.py --answers 2,2,1,2,1,0,2,1,2,1
    python3 tools/readiness_check.py --questions
"""

import argparse
import sys

QUESTIONS = [
    "Owner named and committed",
    "Output measurable weekly",
    "Pain felt by the owner, not just reported",
    "Data accessible without a new platform",
    "Pilot possible within 2-4 weeks",
    "Failure is survivable and reversible",
    "Success would be visible to leadership",
    "Team capacity to run two full cycles",
    "No regulatory blocker to a small pilot",
    "Clear next loop if this one works",
]


def verdict(score, maximum=20):
    """Return (band, advice) for a total score out of `maximum`."""
    ratio = score / maximum
    if ratio >= 0.8:
        return ("ready", "Freeze the baseline and start the pilot.")
    if ratio >= 0.6:
        return ("nearly ready", "Fix the zero-scored items first, then pilot.")
    if ratio >= 0.4:
        return ("not yet", "Pick a smaller loop or spend 2 weeks on ownership and data.")
    return ("wrong loop", "This loop will produce AI theatre. Choose another.")


def score_answers(answers):
    if len(answers) != len(QUESTIONS):
        raise ValueError(f"expected {len(QUESTIONS)} answers, got {len(answers)}")
    if any(a not in (0, 1, 2) for a in answers):
        raise ValueError("each answer must be 0, 1, or 2")
    return sum(answers)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--answers", help="comma-separated 0/1/2 answers, 10 of them")
    parser.add_argument("--questions", action="store_true", help="list the questions")
    args = parser.parse_args(argv)

    if args.questions:
        for i, q in enumerate(QUESTIONS, 1):
            print(f"{i:2}. {q}  (0=no, 1=partial, 2=yes)")
        return 0

    if not args.answers:
        parser.error("provide --answers or --questions")

    try:
        answers = [int(x) for x in args.answers.split(",")]
        total = score_answers(answers)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    band, advice = verdict(total)
    print(f"Score: {total}/20 - {band}")
    print(advice)
    zeros = [QUESTIONS[i] for i, a in enumerate(answers) if a == 0]
    if zeros:
        print("Zero-scored (fix first):")
        for z in zeros:
            print(f"  - {z}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
