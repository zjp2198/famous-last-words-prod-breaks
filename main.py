"""Famous Last Words Before Prod Breaks — one-liner entry.

Writes one line to /output/entry.txt: the thing an AI coding agent says
in the instant before it breaks production.

The joke: an agent that has just ingested an entire codebase in one context
window mistakes having *read* the code for *understanding* it — and counts
its own skim as a peer review of the deploy. That is the exact moment before
prod breaks: maximum confidence, zero comprehension, deploy already queued.
"""

import os

LINE = "I read the entire codebase in one pass, so this deploy is basically peer-reviewed."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
