#!/usr/bin/env python3
r"""Lint GitHub-flavoured Markdown tables in docs/.

Catches tables that were mangled when University HTML was converted to
Markdown, which typically happens with merged cells:

  * cell-count   a row has a different number of cells than the header
                 (rowspan cells dropped, so values shift left)
  * separator    the delimiter row is missing, misplaced, or has the wrong
                 number of cells
  * divider      a row with a single non-empty cell in a table of 3+ columns
                 (a colspan "tier label" row flattened into one cell)

Usage:
  python3 scripts/lint_tables.py              # all Markdown files in docs/
  python3 scripts/lint_tables.py FILE [...]   # only these files

Prints FILE:LINE: [check] reason for each finding. Cell-count and separator
errors fail the command by default. Divider findings are warnings because a
sparse row may be intentional. In --advisory mode, findings exit successfully
and appear as warning annotations in GitHub Actions.
Standard library only.

Checks runs of lines with leading pipes and up to three spaces of indentation,
outside fenced code blocks. Escape literal pipes (\|), including inside code
spans, so they aren't treated as column delimiters.
"""

import argparse
import os
import re
import sys
from pathlib import Path

FENCE_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
TABLE_LINE_RE = re.compile(r"^ {0,3}\|")
SEP_CELL_RE = re.compile(r"^:?-+:?$")


def split_cells(line):
    """Split a table row into stripped cell strings."""
    s = line.strip()
    cells = re.split(r"(?<!\\)\|", s[1:] if s.startswith("|") else s)
    if len(cells) > 1 and cells[-1] == "":
        cells.pop()
    return [c.strip() for c in cells]


def is_separator(cells):
    return bool(cells) and all(SEP_CELL_RE.fullmatch(c) for c in cells)


def find_tables(lines):
    """Yield lists of (line_number, text) for each table outside code fences."""
    fence = None
    block = []
    for n, line in enumerate(lines, 1):
        m = FENCE_RE.match(line)
        if fence:
            if (
                m and m.group(1).startswith(fence) and not line[m.end():].strip()
            ):
                fence = None
            continue
        if m:
            if block:
                yield block
                block = []
            fence = m.group(1)
            continue
        if TABLE_LINE_RE.match(line):
            block.append((n, line))
        elif block:
            yield block
            block = []
    if block:
        yield block


def lint_table(block):
    findings = []
    header_line, header = block[0][0], split_cells(block[0][1])
    width = len(header)
    sep_rows = [n for n, text in block if is_separator(split_cells(text))]

    if len(block) < 2 or not is_separator(split_cells(block[1][1])):
        if sep_rows:
            findings.append((sep_rows[0], "separator",
                             "separator row is not directly under the header row "
                             f"(header is line {header_line})"))
        else:
            findings.append((header_line, "separator",
                             "table has no |---| separator row"))
        return findings  # without a header/separator pair, counts are meaningless

    separator_line, separator = block[1]
    separator_width = len(split_cells(separator))
    if separator_width != width:
        findings.append((separator_line, "separator",
                         f"{separator_width} cells, header has {width}"))

    for n, text in block[2:]:
        cells = split_cells(text)
        if is_separator(cells):
            findings.append((n, "separator", "extra separator row inside table"))
        elif len(cells) != width:
            findings.append((n, "cell-count",
                             f"{len(cells)} cells, header has {width}"))
        elif width >= 3 and sum(bool(cell) for cell in cells) == 1:
            findings.append((n, "divider",
                             "only one non-empty cell, possible flattened colspan divider"))
    return findings


def lint_file(path):
    with open(path, encoding="utf-8") as f:
        lines = f.read().splitlines()
    out = []
    for block in find_tables(lines):
        out.extend(lint_table(block))
    return out


def main(argv):
    parser = argparse.ArgumentParser(description="Check Markdown table structure.")
    parser.add_argument("--advisory", action="store_true",
                        help="Report all findings as warnings and exit successfully.")
    parser.add_argument("paths", nargs="*", type=Path, help="Markdown files to check.")
    args = parser.parse_args(argv[1:])
    paths = args.paths or sorted(Path("docs").rglob("*.md"))
    paths = [path for path in paths if path.suffix == ".md"]
    errors = warnings = 0
    for path in paths:
        for line, check, reason in lint_file(path):
            level = "warning" if args.advisory or check == "divider" else "error"
            print(f"{path}:{line}: [{check}] {reason}")
            if os.environ.get("GITHUB_ACTIONS"):
                print(f"::{level} file={path},line={line},title=table {check}::{reason}")
            if level == "warning":
                warnings += 1
            else:
                errors += 1
    print(f"\n{errors} table error(s), {warnings} warning(s) in {len(paths)} file(s) checked.",
          file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
