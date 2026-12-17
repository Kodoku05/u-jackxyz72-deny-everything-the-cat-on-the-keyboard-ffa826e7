#!/usr/bin/env python3
"""Deny Everything: The Cat on the Keyboard.

Writes the one-frame picture to /output/entry.png. The artwork was
generated at build time and is committed beside this program as
entry.png; at grade time this program only copies it, using nothing
but the Python standard library, so it runs in any sandbox.

The gag, in one glance: a chubby orange tabby sprawled across the
keyboard, one paw still planted on the keys beside ENTER, the other
paw raised in denial, huge innocent who-me eyes — while the screen
behind it glows with the gibberish it just typed, already SENT to
47 people, next to a sticky note that reads "Don't press send!".
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        print(f"missing artwork: {source}", file=sys.stderr)
        return 1

    # The harness reads /output/entry.png; allow an override for
    # local testing without changing the graded behaviour.
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, dest)

    size = os.path.getsize(dest)
    print(f"wrote {dest} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
