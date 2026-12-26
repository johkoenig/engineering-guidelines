# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors

"""Contract test for rule example fences (#173).

Rule examples must render as independent fenced code blocks under their good/bad
headings. The merged-fence pattern wraps the good and bad examples of a rule file
in one outer fence with four or more backticks; under CommonMark a closing fence
needs at least as many backticks as the opening fence, so the inner triple-backtick
separators, the good/bad headings, and following rule sections are swallowed into a
single rendered code block. This test parses every rules/EG-*.md file with the
pinned CommonMark parser and fails on the merged-fence pattern. Synthetic fixtures
prove that the merged pattern is detected and the separated pattern passes.
"""

import re
import unittest
from pathlib import Path

from markdown_it import MarkdownIt

RULES_DIR = Path(__file__).resolve().parents[1] / "rules"
EXAMPLE_HEADING = re.compile(r"^#{1,3} ([✅❌].*)$")

MERGED_FIXTURE = """# Rule

## Examples

### ✅ Good

````python
good_example()
```text
### ❌ Bad

```python
bad_example()
````
"""

SEPARATED_FIXTURE = """# Rule

## Examples

### ✅ Good

```python
good_example()
```

### ❌ Bad

```python
bad_example()
```
"""


def heading_texts(text: str) -> set[str]:
    """Return the rendered heading texts of a Markdown document.

    Args:
        text (str): Markdown document to parse with the CommonMark parser.

    Returns:
        set[str]: Heading contents without the leading hashes.
    """
    tokens = MarkdownIt("commonmark").parse(text)
    headings = set()
    for index, token in enumerate(tokens):
        if token.type == "heading_open" and index + 1 < len(tokens) and tokens[index + 1].type == "inline":
            headings.add(tokens[index + 1].content)
    return headings


def fence_defects(text: str) -> list[str]:
    """Return the fence defects of a Markdown document.

    A defect is a fence opened with four or more backticks (the merged-fence
    pattern) or an example heading that the CommonMark parser does not render as
    a heading because a fence swallowed it.

    Args:
        text (str): Markdown document to inspect.

    Returns:
        list[str]: One entry per defect, empty when the document is clean.
    """
    defects = []
    for token in MarkdownIt("commonmark").parse(text):
        if token.type == "fence" and len(token.markup) >= 4:
            defects.append(f"outer fence {token.markup} ({token.info or 'no language'}) merges example blocks")
    headings = heading_texts(text)
    for line in text.splitlines():
        match = EXAMPLE_HEADING.match(line)
        if match and match.group(1) not in headings:
            defects.append(f"example heading is swallowed by a fence: {line}")
    return defects


class RuleExampleFenceTests(unittest.TestCase):
    """Parse all rule files and prove the fixtures distinguish both patterns."""

    def test_rule_files_have_independent_example_fences(self) -> None:
        """Every rule file renders each example as its own fenced block."""
        for path in sorted(RULES_DIR.glob("EG-*.md")):
            with self.subTest(rule=path.name):
                self.assertEqual([], fence_defects(path.read_text(encoding="utf-8")))

    def test_merged_fence_fixture_is_detected(self) -> None:
        """The synthetic merged-fence fixture fails the contract."""
        self.assertTrue(fence_defects(MERGED_FIXTURE))

    def test_separated_fence_fixture_passes(self) -> None:
        """The synthetic separated-fence fixture passes the contract."""
        self.assertEqual([], fence_defects(SEPARATED_FIXTURE))


if __name__ == "__main__":
    unittest.main()
