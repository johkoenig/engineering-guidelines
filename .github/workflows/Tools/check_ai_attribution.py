# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors

"""Check AI attribution consistency in commits (EG-DEV-40).

DEV-40 form: AI involvement in a commit is disclosed by a Co-Authored-By
trailer crediting the AI tool, followed by exactly one "AI: <model>" line
naming the model used. Rules checked:

1. AI involvement = the git Author is a known AI tool, or a Co-Authored-By
   trailer credits a known AI tool, or an "AI: <model>" line is present.
2. Every commit with AI involvement needs an "AI: <model>" line.
3. Every commit with AI involvement needs a Co-Authored-By trailer crediting
   the AI tool — unless the AI tool is the git Author (metadata already
   credits it).
4. If the AI tool is the git Author, a human operator must appear as
   Co-Authored-By.
5. "Assisted-by" lines are retired and never allowed.

Usage:
    python3 .github/workflows/Tools/check_ai_attribution.py <base-sha> <head-sha>
    python3 .github/workflows/Tools/check_ai_attribution.py HEAD~3 HEAD
"""

import os
import re
import subprocess
import sys

# Known AI tool email patterns (domain-based matching)
AI_TOOL_PATTERNS = [
    r"vibe@mistral\.ai",           # Mistral Vibe
    r"copilot@github\.com",         # GitHub Copilot
    r"noreply@anthropic\.com",      # Claude / Anthropic
    r"noreply@openai\.com",         # OpenAI
]

# Known AI tool name patterns (for Author and Co-Authored-By name fields)
AI_TOOL_NAMES = [
    r"Mistral Vibe",
    r"GitHub Copilot",
    r"Claude",
    r"ChatGPT",
    r"Cursor",
    r"Windsurf",
    r"Vibe Nuage Agent",
]


def get_commits(base_sha: str, head_sha: str) -> list[tuple[str, str, str]]:
    """Get (author name, author email, message) for commits between base and head.

    Args:
        base_sha (str): Git revision marking the start of the range (exclusive).
        head_sha (str): Git revision marking the end of the range (inclusive).

    Returns:
        list[tuple[str, str, str]]: One (author name, author email, message) tuple
            per commit in the range.
    """
    result = subprocess.run(
        ["git", "log", "--format=%an%x1f%ae%x1f%B%x1e", f"{base_sha}..{head_sha}"],
        capture_output=True,
        text=True,
        check=True,
    )
    commits = []
    for record in result.stdout.split("\x1e"):
        if not record.strip():
            continue
        parts = record.split("\x1f", 2)
        if len(parts) != 3:
            continue
        name, email, message = parts
        commits.append((name.strip(), email.strip(), message.strip()))
    return commits


def matches_ai_tool(name: str, email: str) -> bool:
    """Check if a name/email pair belongs to a known AI tool.

    Args:
        name (str): Author or co-author name from the commit metadata.
        email (str): Author or co-author email address from the commit metadata.

    Returns:
        bool: True when the email or the name matches a known AI tool pattern.
    """
    for pattern in AI_TOOL_PATTERNS:
        if re.search(pattern, email, re.IGNORECASE):
            return True
    for pattern in AI_TOOL_NAMES:
        if re.search(pattern, name, re.IGNORECASE):
            return True
    return False


def has_ai_coauthor(message: str) -> bool:
    """Check if message has a Co-Authored-By trailer with a known AI tool.

    Args:
        message (str): Full commit message to scan.

    Returns:
        bool: True when a Co-Authored-By trailer credits a known AI tool.
    """
    coauthor_pattern = re.compile(r"Co-Authored-By:\s*(.+?)\s*<(.+?)>", re.IGNORECASE)
    for match in coauthor_pattern.finditer(message):
        if matches_ai_tool(match.group(1), match.group(2)):
            return True
    return False


def has_any_coauthor(message: str) -> bool:
    """Check if message has any Co-Authored-By trailer.

    Args:
        message (str): Full commit message to scan.

    Returns:
        bool: True when at least one Co-Authored-By trailer is present.
    """
    return bool(re.search(r"^Co-Authored-By:", message, re.MULTILINE | re.IGNORECASE))


def has_ai_model_line(message: str) -> bool:
    """Check if message has an 'AI: <model>' line.

    Args:
        message (str): Full commit message to scan.

    Returns:
        bool: True when an 'AI: <model>' line is present.
    """
    return bool(re.search(r"^AI:\s*\S+", message, re.MULTILINE | re.IGNORECASE))


def has_assisted_by_line(message: str) -> bool:
    """Check if message has a retired 'Assisted-by: <model>' line.

    Args:
        message (str): Full commit message to scan.

    Returns:
        bool: True when a retired 'Assisted-by:' line is present.
    """
    return bool(re.search(r"^Assisted-by:\s*\S+", message, re.MULTILINE | re.IGNORECASE))


def is_ancestor(sha: str, head: str) -> bool:
    """Return True when sha is an ancestor of head.

    Args:
        sha (str): Git revision to test as the possible ancestor.
        head (str): Git revision whose history is searched.

    Returns:
        bool: True when sha is an ancestor of head.
    """
    result = subprocess.run(["git", "merge-base", "--is-ancestor", sha, head], capture_output=True)
    return result.returncode == 0


def main() -> int:
    """Check AI attribution consistency for all commits in the given range (EG-DEV-40).

    Returns:
        int: 0 when every commit complies, 1 on usage errors or attribution
            findings, 2 on baseline configuration errors.
    """
    if len(sys.argv) != 3:
        print("Usage: check_ai_attribution.py <base-sha> <head-sha>")
        return 1

    base_sha, head_sha = sys.argv[1], sys.argv[2]
    original_base = base_sha
    baseline = os.environ.get("BASELINE_SHA")
    if baseline and original_base != head_sha:
        # Grandfather clause: commits up to the baseline predate the AI:-line
        # form (EG-DEV-40) and are exempt, like the commitlint baseline.
        if not is_ancestor(baseline, head_sha):
            print(f"ERROR: BASELINE_SHA {baseline} is not an ancestor of {head_sha}")
            return 2
        base_sha = baseline
    commits = get_commits(base_sha, head_sha)
    if not commits and original_base != head_sha:
        print(f"ERROR: empty commit range {base_sha}..{head_sha} although {original_base}..{head_sha} is non-empty; check BASELINE_SHA")
        return 2

    errors = 0
    for author_name, author_email, msg in commits:
        first_line = msg.splitlines()[0] if msg.splitlines() else ""
        short_msg = first_line[:72]
        author_is_ai = matches_ai_tool(author_name, author_email)
        ai_coauthor = has_ai_coauthor(msg)
        any_coauthor = has_any_coauthor(msg)
        has_model = has_ai_model_line(msg)
        has_assisted = has_assisted_by_line(msg)
        ai_involved = author_is_ai or ai_coauthor or has_model or has_assisted

        if has_assisted:
            print(f"ERROR: 'Assisted-by' line is retired; use Co-Authored-By plus one 'AI: <model>' line (EG-DEV-40): {short_msg}")
            errors += 1
        if ai_involved:
            if not has_model:
                print(f"ERROR: AI involvement without 'AI: <model>' line (EG-DEV-40): {short_msg}")
                errors += 1
            if not author_is_ai and not ai_coauthor:
                print(f"ERROR: AI involvement without Co-Authored-By trailer crediting the AI tool (EG-DEV-40): {short_msg}")
                errors += 1
            if author_is_ai and not any_coauthor:
                print(f"ERROR: AI tool as Author without human Co-Authored-By operator (EG-DEV-40): {short_msg}")
                errors += 1

    if errors > 0:
        print(f"\n{errors} AI attribution error(s) found. See EG-DEV-40.")
        return 1

    print("AI attribution check passed (EG-DEV-40).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
