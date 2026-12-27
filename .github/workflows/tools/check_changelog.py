# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors

"""Changelog structure and entry check (EG-DOC-41, Keep a Changelog).

Verifies that CHANGELOG.md follows Keep a Changelog: an Unreleased section
with the six categories (Added, Changed, Deprecated, Removed, Fixed, Security)
and release sections newest first under version-tag headings. Every entry in
Unreleased and every release section must occupy one physical Markdown source
line, contain at most 140 visible-source Unicode code points, and end with a
Markdown link to its ticket or pull request. No release history is exempt.

Usage:
    python3 .github/workflows/tools/check_changelog.py
"""

from dataclasses import dataclass
import re
import sys

CHANGELOG = "CHANGELOG.md"
CATEGORIES = ("Added", "Changed", "Deprecated", "Removed", "Fixed", "Security")
VERSION_HEADING = re.compile(r"^## \[(\d+)\.(\d+)\.(\d+)\]", re.MULTILINE)
SECTION_HEADING = re.compile(r"^## \[([^\]]+)\]")
RELEASE_NAME = re.compile(r"^\d+\.\d+\.\d+(?:[-+].*)?$")
BACKTICK_RUN = re.compile(r"`+")
TICKET_OR_PR_DESTINATION = re.compile(r"(?:^|/)(?:issues|tickets|pull|pulls)/\d+(?=[/?#\s]|$)")
MAX_VISIBLE_CODE_POINTS = 140

CodeSpan = tuple[int, int, int, int]


@dataclass(frozen=True)
class MarkdownLink:
    """Source locations and values of one inline Markdown link.

    Attributes:
        start (int): Zero-based position of the label's opening square bracket.
        end (int): Exclusive position after the destination's closing parenthesis.
        label (str): Link label without its outer square brackets.
        destination (str): Link destination without surrounding parentheses.
        destination_start (int): Zero-based start of the destination.
        destination_end (int): Exclusive end of the destination.
    """

    start: int
    end: int
    label: str
    destination: str
    destination_start: int
    destination_end: int


def _code_span_end(text: str, start: int) -> int | None:
    """Find the end of a backtick code span.

    Args:
        text (str): Markdown source to scan.
        start (int): Zero-based position of an opening backtick run.

    Returns:
        int | None: Exclusive end of the code span, or None when it is unclosed.
    """
    opening = BACKTICK_RUN.match(text, start)
    if opening is None:
        return None
    delimiter = opening.group(0)
    search_from = opening.end()
    while True:
        closing = text.find(delimiter, search_from)
        if closing < 0:
            return None
        closing_run = BACKTICK_RUN.match(text, closing)
        if closing_run is not None and closing_run.group(0) == delimiter:
            return closing_run.end()
        search_from = closing_run.end() if closing_run is not None else closing + 1


def _matching_delimiter(text: str, start: int, opening: str, closing: str) -> int:
    """Find a balanced Markdown delimiter outside code spans and escapes.

    Args:
        text (str): Markdown source to scan.
        start (int): Zero-based position of the opening delimiter.
        opening (str): Opening delimiter character.
        closing (str): Closing delimiter character.

    Returns:
        int: Zero-based position of the matching closing delimiter, or -1.
    """
    depth = 0
    index = start
    while index < len(text):
        char = text[index]
        if char == "\\":
            index += 2
            continue
        if char == "`":
            code_end = _code_span_end(text, index)
            if code_end is not None:
                index = code_end
                continue
        if char == opening:
            depth += 1
        elif char == closing:
            depth -= 1
            if depth == 0:
                return index
        index += 1
    return -1


def _find_links(text: str) -> list[MarkdownLink]:
    """Parse inline Markdown links outside code spans.

    Args:
        text (str): Markdown source to scan.

    Returns:
        list[MarkdownLink]: Links in source order, including nested delimiters.
    """
    links: list[MarkdownLink] = []
    index = 0
    while index < len(text):
        if text[index] == "`":
            code_end = _code_span_end(text, index)
            if code_end is not None:
                index = code_end
                continue
        if text[index] == "[":
            label_end = _matching_delimiter(text, index, "[", "]")
            if label_end >= 0 and label_end + 1 < len(text) and text[label_end + 1] == "(":
                destination_end = _matching_delimiter(text, label_end + 1, "(", ")")
                if destination_end >= 0:
                    links.append(
                        MarkdownLink(
                            start=index,
                            end=destination_end + 1,
                            label=text[index + 1 : label_end],
                            destination=text[label_end + 2 : destination_end],
                            destination_start=label_end + 2,
                            destination_end=destination_end,
                        )
                    )
                    index = destination_end + 1
                    continue
        index += 1
    return links


def _find_code_spans(text: str) -> list[CodeSpan]:
    """Locate code spans and their content boundaries.

    Args:
        text (str): Markdown source to scan.

    Returns:
        list[CodeSpan]: (start, content start, content end, end) tuples in source order.
    """
    spans: list[CodeSpan] = []
    index = 0
    while index < len(text):
        if text[index] != "`":
            index += 1
            continue
        opening = BACKTICK_RUN.match(text, index)
        if opening is None:
            index += 1
            continue
        code_end = _code_span_end(text, index)
        if code_end is None:
            index = opening.end()
            continue
        closing_start = code_end - len(opening.group(0))
        spans.append((index, opening.end(), closing_start, code_end))
        index = code_end
    return spans


def _is_intraword_delimiter(text: str, start: int, end: int) -> bool:
    """Check whether an underscore run is literal intraword text.

    Args:
        text (str): Masked Markdown source to inspect.
        start (int): Zero-based start of the delimiter run.
        end (int): Exclusive end of the delimiter run.

    Returns:
        bool: True when alphanumeric characters surround the run.
    """
    return start > 0 and end < len(text) and text[start - 1].isalnum() and text[end].isalnum()


def _emphasis_delimiters(entry: str) -> set[int]:
    """Locate paired emphasis delimiters, leaving literal marker characters visible.

    Args:
        entry (str): One changelog entry to inspect.

    Returns:
        set[int]: Zero-based source positions of paired emphasis delimiters.
    """
    masked = list(entry)
    for start, _, _, end in _find_code_spans(entry):
        masked[start:end] = " " * (end - start)
    for link in _find_links(entry):
        masked[link.destination_start : link.destination_end] = " " * (link.destination_end - link.destination_start)
    text = "".join(masked)
    open_runs: dict[str, list[tuple[int, int]]] = {"*": [], "_": [], "~": []}
    delimiters: set[int] = set()
    for match in re.finditer(r"\*+|_+|~+", text):
        start, end = match.span()
        marker = match.group(0)[0]
        length = end - start
        if marker == "~" and length != 2:
            continue
        if start > 0 and text[start - 1] == "\\":
            continue
        before = text[start - 1] if start > 0 else " "
        after = text[end] if end < len(text) else " "
        can_open = not after.isspace()
        can_close = not before.isspace()
        if marker == "_" and _is_intraword_delimiter(text, start, end):
            can_open = False
            can_close = False
        stack = open_runs[marker]
        paired = False
        if can_close:
            for open_index in range(len(stack) - 1, -1, -1):
                open_start, open_end = stack[open_index]
                if open_end - open_start == length:
                    stack.pop(open_index)
                    delimiters.update(range(open_start, open_end))
                    delimiters.update(range(start, end))
                    paired = True
                    break
        if can_open and not paired:
            stack.append((start, end))
    return delimiters


def _visible_source(entry: str) -> str:
    """Remove invisible Markdown syntax while retaining visible source characters.

    Link destination contents are removed without removing link labels or any
    square brackets and parentheses. Code-span delimiters and emphasis markers
    outside code spans are removed; code-span content remains unchanged.

    Args:
        entry (str): One changelog entry, optionally with joined continuations.

    Returns:
        str: Normalized visible-source text used for the code-point measurement.
    """
    code_by_start = {span[0]: span for span in _find_code_spans(entry)}
    destinations = {link.destination_start: link.destination_end for link in _find_links(entry)}
    emphasis_delimiters = _emphasis_delimiters(entry)
    visible: list[str] = []
    index = 0
    while index < len(entry):
        code_span = code_by_start.get(index)
        if code_span is not None:
            _, content_start, content_end, code_end = code_span
            visible.append(entry[content_start:content_end])
            index = code_end
            continue
        destination_end = destinations.get(index)
        if destination_end is not None and destination_end > index:
            index = destination_end
            continue
        if index not in emphasis_delimiters:
            visible.append(entry[index])
        index += 1
    return re.sub(r"\s+", " ", "".join(visible)).strip()


def visible_source_length(entry: str) -> int:
    """Measure an entry in visible-source Unicode code points.

    Args:
        entry (str): One changelog entry, optionally with joined continuations.

    Returns:
        int: Number of Unicode code points after Markdown normalization.
    """
    return len(_visible_source(entry))


def _has_open_parenthesis(text: str, end: int) -> bool:
    """Check whether an outer parenthesis remains open before a link.

    Args:
        text (str): Complete changelog entry.
        end (int): Zero-based position before the final link label.

    Returns:
        bool: True when an unmatched opening parenthesis precedes the link.
    """
    prefix = text[:end]
    ignored = [(link.start, link.end) for link in _find_links(prefix)]
    ignored.extend((span[0], span[3]) for span in _find_code_spans(prefix))
    ignored.sort(key=lambda span: (span[0], -span[1]))
    balance = 0
    index = 0
    interval = 0
    while index < len(prefix):
        while interval < len(ignored) and ignored[interval][1] <= index:
            interval += 1
        if interval < len(ignored) and ignored[interval][0] == index:
            index = ignored[interval][1]
            interval += 1
            continue
        char = prefix[index]
        if char == "(":
            balance += 1
        elif char == ")" and balance > 0:
            balance -= 1
        index += 1
    return balance > 0


def _final_link_error(entry: str) -> str | None:
    """Validate the final ticket or pull request link and its suffix.

    Args:
        entry (str): One changelog entry, optionally with joined continuations.

    Returns:
        str | None: An error message when the final link is invalid, otherwise None.
    """
    links = _find_links(entry)
    if not links:
        return "entry must end with a final Markdown ticket or pull request link"
    link = links[-1]
    is_image = link.start > 0 and entry[link.start - 1] == "!"
    if is_image or not TICKET_OR_PR_DESTINATION.search(link.destination):
        return "entry must end with a final Markdown ticket or pull request link"
    suffix = entry[link.end :].rstrip()
    valid_suffix = suffix == "" or (suffix == ")" and _has_open_parenthesis(entry, link.start))
    if not valid_suffix:
        return "entry must end with a final Markdown ticket or pull request link; text or punctuation after the final link is not allowed"
    return None


def entry_errors(content: str) -> list[str]:
    """Return layout, visible-length, and final-link errors for all entries.

    Every entry in Unreleased and every release section is in scope. Continuation
    lines are joined with one space only for the diagnostic length measurement;
    their physical presence remains an independent violation.

    Args:
        content (str): Changelog content to scan.

    Returns:
        list[str]: One or more error messages per invalid entry.
    """
    errors: list[str] = []
    lines = content.splitlines()
    in_scope = False
    index = 0
    while index < len(lines):
        line = lines[index]
        heading = SECTION_HEADING.match(line)
        if heading:
            name = heading.group(1)
            in_scope = name.lower() == "unreleased" or RELEASE_NAME.match(name) is not None
            index += 1
            continue
        if in_scope and line.startswith("- "):
            entry_lines = [line]
            next_index = index + 1
            while next_index < len(lines):
                next_line = lines[next_index]
                if next_line.startswith((" ", "\t")) and next_line.strip():
                    entry_lines.append(next_line)
                    next_index += 1
                    continue
                if not next_line.strip():
                    continuation_index = next_index + 1
                    while continuation_index < len(lines) and not lines[continuation_index].strip():
                        continuation_index += 1
                    if (
                        continuation_index < len(lines)
                        and lines[continuation_index].startswith((" ", "\t"))
                        and lines[continuation_index].strip()
                    ):
                        next_index = continuation_index
                        continue
                    break
                if (
                    next_line.startswith(("- ", "* ", "+ ", "<!--", "```", "~~~", "|"))
                    or re.match(r"^#{1,6}\s", next_line)
                    or re.match(r"^\[[^]]+\]:", next_line)
                    or re.match(r"^\d+[.)]\s+", next_line)
                    or re.match(r"^(?:=+|-{3,})\s*$", next_line)
                ):
                    break
                entry_lines.append(next_line)
                next_index += 1
            entry = " ".join(part.strip() for part in entry_lines)
            if len(entry_lines) != 1:
                errors.append(
                    f"entry must occupy exactly one physical Markdown source line; continuation lines are not allowed: "
                    f"{line[:60]} (EG-DOC-41)"
                )
            length = visible_source_length(entry)
            if length > MAX_VISIBLE_CODE_POINTS:
                errors.append(
                    f"entry is {length} visible-source code points, at most {MAX_VISIBLE_CODE_POINTS} allowed: "
                    f"{line[:60]} (EG-DOC-41)"
                )
            final_link_error = _final_link_error(entry)
            if final_link_error is not None:
                errors.append(f"{final_link_error}: {line[:60]} (EG-DOC-41)")
            index = next_index
            continue
        index += 1
    return errors


def changelog_errors(content: str) -> list[str]:
    """Return Keep-a-Changelog structure and entry errors for a changelog document.

    Args:
        content (str): Changelog content to validate.

    Returns:
        list[str]: Structure errors plus entry errors from every release section.
    """
    errors = []
    unreleased = re.search(r"^## \[?Unreleased\]?", content, re.MULTILINE)
    if not unreleased:
        errors.append("missing '## [Unreleased]' heading (EG-DOC-41)")
    else:
        first_release = VERSION_HEADING.search(content)
        section_end = first_release.start() if first_release else len(content)
        section = content[unreleased.end() : section_end]
        for category in CATEGORIES:
            if not re.search(rf"^### {category}\s*$", section, re.MULTILINE):
                errors.append(f"Unreleased section misses category '### {category}' (EG-DOC-41)")
    versions = [(int(major), int(minor), int(patch)) for major, minor, patch in VERSION_HEADING.findall(content)]
    if not versions:
        errors.append("no release version headings found (EG-DOC-41)")
    elif versions != sorted(versions, reverse=True):
        errors.append("release sections are not newest first (EG-DOC-41)")
    errors.extend(entry_errors(content))
    return errors


def main() -> int:
    """Check CHANGELOG.md against the Keep a Changelog structure and EG-DOC-41.

    Returns:
        int: 0 when the changelog is valid, 1 on findings, 2 when the file cannot be read.
    """
    try:
        with open(CHANGELOG, encoding="utf-8") as changelog_file:
            content = changelog_file.read()
    except OSError as read_error:
        print(f"ERROR: cannot read {CHANGELOG}: {read_error}")
        return 2
    errors = changelog_errors(content)
    for error in errors:
        print(f"ERROR: {error}")
    if errors:
        return 1
    print("Changelog follows Keep a Changelog and EG-DOC-41.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
