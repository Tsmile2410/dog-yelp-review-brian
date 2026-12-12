"""Repository root entrypoint compatible with `python3 -P -s main.py`."""

from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from action_module import run


def main() -> int:
    return run()


if __name__ == "__main__":
    raise SystemExit(main())
