# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors
"""Strip spaces from Markdown table separator rows.

Stock mdformat-gfm pads separator cells (`| --- |`); EG-DOC-31 requires the space-free
form (`|---|`) because some renderers choke on padded separators. Run after mdformat.
"""

import re
import sys

SEPARATOR = re.compile(r"^\|[-: |]+\|$")


def tighten(line: str) -> str:
    if SEPARATOR.match(line):
        return re.sub(r"\s*([-:])\s*", r"\1", line)
    return line


def main() -> int:
    for path in sys.argv[1:]:
        with open(path, encoding="utf-8") as handle:
            lines = handle.read().splitlines(keepends=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.writelines(tighten(line) for line in lines)
    return 0


if __name__ == "__main__":
    sys.exit(main())
