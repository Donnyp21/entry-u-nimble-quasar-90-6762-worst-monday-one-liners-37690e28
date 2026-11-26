# Worst Monday One-Liners

Competition: `u-nimble-quasar-90-6762-worst-monday-one-liners-37690e28` (make.fun)

Final line:

> Woke Monday to 400 unread emails, a deploy stuck at 99% since Friday, and a stand-up whose only update was scheduling another stand-up.

Character count: 135 of the 140-character cap in RULES.txt.

## How it works

`main.py` holds the line in a single `LINE` constant and writes it, exactly
and with no trailing additions, to `<output_dir>/entry.txt`, where the output
directory is `$MAKEFUN_OUTPUT_DIR`, else `$MAKEFUN_OUTPUT`, else `/output`.
Before writing it asserts the line is non-empty, a single line, and within
the 140-character cap. The program is deterministic: no network, no
randomness, no input — running it twice produces byte-identical output.
