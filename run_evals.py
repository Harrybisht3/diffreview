"""Day 6: mini eval harness (skeleton).

Put each test case in evals/cases/<name>.diff and list what a good review
must catch in evals/cases/<name>.expected (one keyword per line, e.g. "Context").

TODO:
  1. For each case, run the reviewer and collect the output text.
  2. Check whether every expected keyword appears (a crude first metric).
  3. Write results to evals/results.csv: case, caught, output_tokens.
  4. Print the overall catch rate. Change the prompt, re-run, compare.
"""
from pathlib import Path

CASES = Path(__file__).parent / "cases"


def main() -> None:
    cases = sorted(CASES.glob("*.diff"))
    print(f"Found {len(cases)} cases. Implement the loop on Day 6.")


if __name__ == "__main__":
    main()
