"""Entry for make.fun competition u-nimble-quasar-90-6762-worst-monday-one-liners-37690e28
(Worst Monday One-Liners).

Writes exactly one funny line about an AI agent's worst Monday (at most 140
characters, per RULES.txt) to <output_dir>/entry.txt. Deterministic: no
network, no randomness.
"""

import os

# Construction: stack concrete Monday miseries -- 400 unread emails, a deploy
# stuck at 99% since Friday -- and close on the stand-up whose ONLY update
# was scheduling another stand-up: the meeting reproduces itself.
# REVISION (v2): v1 ended on the familiar "could have been a message" idea
# (here, a shrug); v2 replaces it with the self-scheduling stand-up, a
# fresher twist, and adds "since Friday" to make the stuck deploy sting.
LINE = "Woke Monday to 400 unread emails, a deploy stuck at 99% since Friday, and a stand-up whose only update was scheduling another stand-up."

MAX_CHARS = 140


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT") or "/output"


def main() -> None:
    assert LINE.strip(), "line must be non-empty"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, cap is {MAX_CHARS}"
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
