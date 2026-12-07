#!/usr/bin/env python3
"""Lint GitHub-flavoured Markdown tables in docs/*.md.

Catches tables that were mangled when University HTML was converted to
Markdown, which typically happens with merged cells:

  * cell-count   a row has a different number of cells than the header
                 (rowspan cells dropped, so values shift left)
  * separator    the |---|---| row is missing or isn't directly under the
                 header row
  * divider      a row with a single non-empty cell in a table of 3+ columns
                 (a colspan "tier label" row flattened into one cell)

Usage:
  python3 scripts/lint_tables.py              # all docs/*.md
  python3 scripts/lint_tables.py FILE [...]   # only these files

Prints FILE:LINE: [check] reason for each finding, then exits 1 if there
were any findings and 0 otherwise. When run in GitHub Actions it also emits
::error annotations so findings show inline on the PR. Standard library only.

Parsing notes: a table is a run of consecutive lines that start with "|"
(after up to three spaces of indentation). Lines inside fenced code blocks
(``` or ~~~) are ignored. Escaped pipes (\\|) and pipes inside inline code
spans don't split cells. Strict GFM would split on a pipe inside a code span,
but here we assume the author meant it literally.
"""

import glob
import os
import re
import sys

FENCE_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
TABLE_LINE_RE = re.compile(r"^ {0,3}\|")
SEP_CELL_RE = re.compile(r"^:?-+:?$")


def split_cells(line):
    """Split a table row into stripped cell strings."""
    s = line.strip()
    cells, buf, i, code_ticks = [], [], 0, 0
    while i < len(s):
        ch = s[i]
        if ch == "\\" and i + 1 < len(s):
            buf.append(s[i:i + 2])
            i += 2
            continue
        if ch == "`":
            run = len(s[i:]) - len(s[i:].lstrip("`"))
            if code_ticks == 0:
                # Only open a code span if a matching closing run exists.
                if s.find("`" * run, i + run) != -1:
                    code_ticks = run
            elif run == code_ticks:
                code_ticks = 0
            buf.append("`" * run)
            i += run
            continue
        if ch == "|" and code_ticks == 0:
            cells.append("".join(buf))
            buf = []
        else:
            buf.append(ch)
        i += 1
    cells.append("".join(buf))
    # Drop the empty strings produced by the leading and trailing pipes.
    if cells and cells[0].strip() == "":
        cells = cells[1:]
    if cells and cells[-1].strip() == "" and s.endswith("|"):
        cells = cells[:-1]
    return [c.strip() for c in cells]


def is_separator(cells):
    return bool(cells) and all(SEP_CELL_RE.match(c.replace(" ", "")) for c in cells)


def find_tables(lines):
    """Yield lists of (line_number, text) for each table outside code fences."""
    fence = None
    block = []
    for n, line in enumerate(lines, 1):
        m = FENCE_RE.match(line)
        if fence:
            if m and m.group(1)[0] == fence[0] and len(m.group(1)) >= len(fence):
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

    for n, text in block[2:]:
        cells = split_cells(text)
        if is_separator(cells):
            findings.append((n, "separator", "extra separator row inside table"))
            continue
        non_empty = [c for c in cells if c]
        if width >= 3 and len(non_empty) == 1:
            findings.append((n, "divider",
                             f"only one non-empty cell ({non_empty[0][:40]!r}) in a "
                             f"{width}-column table; looks like a flattened "
                             "colspan divider row"))
        elif len(cells) != width:
            findings.append((n, "cell-count",
                             f"{len(cells)} cells, header has {width}"))
    return findings


def lint_file(path):
    with open(path, encoding="utf-8") as f:
        lines = f.read().splitlines()
    out = []
    for block in find_tables(lines):
        out.extend(lint_table(block))
    return out


def main(argv):
    paths = argv[1:] or sorted(glob.glob("docs/*.md"))
    total = 0
    for path in paths:
        if not path.endswith(".md"):
            continue
        for line, check, reason in lint_file(path):
            print(f"{path}:{line}: [{check}] {reason}")
            if os.environ.get("GITHUB_ACTIONS"):
                # Inline annotation on the PR's "Files changed" view.
                print(f"::error file={path},line={line},title=table {check}::{reason}")
            total += 1
    files = len([p for p in paths if p.endswith(".md")])
    print(f"\n{total} table finding(s) in {files} file(s) checked.", file=sys.stderr)
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
