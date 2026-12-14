#!/usr/bin/env python3
"""Inventory the frozen upstream option definitions without importing Picard."""

import json
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GROUPS = (
    "ARTISTS_OPTIONS", "TAG_OPTIONS", "TAG_DETAIL_OPTIONS", "WORKPARTS_OPTIONS",
    "GENRE_OPTIONS", "PICARD_OPTIONS", "OTHER_OPTIONS",
)


def main():
    constants = runpy.run_path(str(ROOT / "upstream-classical-extras" / "const.py"))
    inventory = {group: constants[group] for group in GROUPS}
    print(json.dumps(inventory, indent=2, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
