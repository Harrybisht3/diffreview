"""diffreview: pipe a git diff in, get an Android code review out.

Usage:
    git diff | diffreview
    git diff main...HEAD | diffreview --model claude-sonnet-5-5
"""
import argparse
import sys

import anthropic

from diffreview.prompts import SYSTEM_PROMPT, build_user_message

DEFAULT_MODEL = "claude-sonnet-5-5"


def read_diff() -> str:
    if sys.stdin.isatty():
        sys.exit("No diff on stdin. Try: git diff | diffreview")
    diff = sys.stdin.read().strip()
    if not diff:
        sys.exit("Empty diff, nothing to review.")
    return diff


def main() -> None:
    parser = argparse.ArgumentParser(description="Review an Android git diff with Claude.")
    parser.add_argument("--model", default=DEFAULT_MODEL)
    parser.add_argument("--max-tokens", type=int, default=2000)
    args = parser.parse_args()

    diff = read_diff()
    client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY from the environment

    # Day 5 task: switch this to client.messages.stream(...) for progressive output.
    msg = client.messages.create(
        model=args.model,
        max_tokens=args.max_tokens,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": build_user_message(diff)}],
    )

    print(msg.content[0].text)
    print(
        f"\n[tokens in={msg.usage.input_tokens} out={msg.usage.output_tokens}]",
        file=sys.stderr,
    )


if __name__ == "__main__":
    main()
