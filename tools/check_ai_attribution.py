# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors

"""Check AI attribution consistency in commits (EG-GIT-21).

Rules checked:
1. Variant A (human Author): If the commit Author (git metadata) is a human and
   AI assistance was used, an "Assisted-by: <model>" line must be present.
2. Variant B (AI Author): If the commit Author (git metadata) is a known AI tool,
   an "AI: <model>" line must be present and a Co-Authored-By trailer must name
   the human operator.
3. If an "AI: <model>" line is present, a known AI tool must be named as
   Author (metadata).
4. If an "Assisted-by: <model>" line is present, the Author (metadata) must NOT
   be a known AI tool (that would be Variant B, which uses "AI: <model>").

Usage:
    python3 tools/check_ai_attribution.py <base-sha> <head-sha>
    python3 tools/check_ai_attribution.py HEAD~3 HEAD
"""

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
    """Get (author name, author email, message) for commits between base and head."""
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
    """Check if a name/email pair belongs to a known AI tool."""
    for pattern in AI_TOOL_PATTERNS:
        if re.search(pattern, email, re.IGNORECASE):
            return True
    for pattern in AI_TOOL_NAMES:
        if re.search(pattern, name, re.IGNORECASE):
            return True
    return False


def has_ai_coauthor(message: str) -> bool:
    """Check if message has a Co-Authored-By trailer with a known AI tool."""
    coauthor_pattern = re.compile(r"Co-Authored-By:\s*(.+?)\s*<(.+?)>", re.IGNORECASE)
    for match in coauthor_pattern.finditer(message):
        if matches_ai_tool(match.group(1), match.group(2)):
            return True
    return False


def has_any_coauthor(message: str) -> bool:
    """Check if message has any Co-Authored-By trailer."""
    return bool(re.search(r"^Co-Authored-By:", message, re.MULTILINE | re.IGNORECASE))


def has_ai_model_line(message: str) -> bool:
    """Check if message has an 'AI: <model>' line (Variant B)."""
    return bool(re.search(r"^AI:\s*\S+", message, re.MULTILINE | re.IGNORECASE))


def has_assisted_by_line(message: str) -> bool:
    """Check if message has an 'Assisted-by: <model>' line (Variant A)."""
    return bool(re.search(r"^Assisted-by:\s*\S+", message, re.MULTILINE | re.IGNORECASE))


def main() -> int:
    if len(sys.argv) != 3:
        print("Usage: check_ai_attribution.py <base-sha> <head-sha>")
        return 1

    base_sha, head_sha = sys.argv[1], sys.argv[2]
    commits = get_commits(base_sha, head_sha)

    errors = 0
    for author_name, author_email, msg in commits:
        first_line = msg.splitlines()[0] if msg.splitlines() else ""
        short_msg = first_line[:72]
        author_is_ai = matches_ai_tool(author_name, author_email)
        has_coauthor = has_ai_coauthor(msg)
        has_model = has_ai_model_line(msg)
        has_assisted = has_assisted_by_line(msg)

        # Variant B: AI tool as Author
        if author_is_ai:
            if not has_model:
                print(f"ERROR: Commit has AI tool as Author but no 'AI: <model>' line: {short_msg}")
                errors += 1
            elif not has_any_coauthor(msg):
                print(f"ERROR: Commit has AI tool as Author but no Co-Authored-By trailer (human): {short_msg}")
                errors += 1
            if has_assisted:
                print(f"ERROR: Commit has AI tool as Author but uses 'Assisted-by' (Variant A) instead of 'AI:' (Variant B): {short_msg}")
                errors += 1
        # Variant A: human Author with AI assistance
        elif has_assisted:
            if has_model:
                print(f"ERROR: Commit has both 'Assisted-by' (Variant A) and 'AI:' (Variant B) lines: {short_msg}")
                errors += 1
            if has_coauthor:
                print(f"ERROR: Commit has 'Assisted-by' (Variant A) but also credits an AI tool as Co-Author: {short_msg}")
                errors += 1
        # Legacy format detection: AI Co-Author without Assisted-by or AI: line
        elif has_coauthor and not has_model:
            print(f"ERROR: Commit has AI Co-Author but no 'AI: <model>' line (Variant B) or 'Assisted-by: <model>' line (Variant A): {short_msg}")
            errors += 1
        # AI: line without AI Author
        elif has_model and not author_is_ai:
            print(f"ERROR: Commit has 'AI: <model>' line (Variant B) but Author is not a known AI tool: {short_msg}")
            errors += 1

    if errors > 0:
        print(f"\n{errors} AI attribution error(s) found. See EG-GIT-21.")
        return 1

    print("AI attribution check passed (EG-GIT-21).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
