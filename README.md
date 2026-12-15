# diffreview

CLI that reviews Android git diffs with the Claude API.

## Setup

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e .
export ANTHROPIC_API_KEY=your-key-here
```

## Usage

```bash
git diff | diffreview
git diff main...HEAD | diffreview --model claude-sonnet-5-5
```

## Roadmap (Week 1)

- [x] Day 1-2: stdin to Claude, free-text review
- [ ] Day 3: structured output with Pydantic (`schema.py`)
- [ ] Day 4: chunking, noise filtering, retries, flags
- [ ] Day 5: streaming, cost report, prompt caching
- [ ] Day 6: eval harness + results table, then tag v0.1

## Eval results

_Add your catch-rate table here after Day 6._
