# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors

"""Check AI attribution consistency in commit messages (EG-GIT-21).

Rules checked:
1. If a commit has a Co-Authored-By trailer with a known AI tool email,
   an "AI: <model>" line must be present in the commit message.
2. If a commit has an "AI: <model>" line, a Co-Authored-By trailer with
   a known AI tool email must be present.

Usage:
    python3 tools/check_ai_attribution.py <base-sha> <head-sha>
    python3 tools/check_ai_attribution.py HEAD~3 HEAD
"""

import re
import subprocess
import sys

# Known AI tool email patterns (domain-based matching)
AI_TOOL_PATTERNS = [
    r"vibe@mistral.ai",           # Mistral Vibe
    r"copilot@github.com",         # GitHub Copilot
    r"noreply@anthropic.com",      # Claude / Anthropic
    r"noreply@openai.com",         # OpenAI
    r"@users.noreply.github.com", # GitHub noreply (catch-all, check name)
]

# Known AI tool name patterns (for Co-Authored-By name field)
AI_TOOL_NAMES = [
    r"Mistral Vibe",
    r"GitHub Copilot",
    r"Claude",
    r"ChatGPT",
    r"Cursor",
    r"Windsurf",
    r"Vibe Nuage Agent",
]


def get_commit_messages(base_sha: str, head_sha: str) -> list[str]:
    """Get commit messages between base and head."""
    result = subprocess.run(
        ["git", "log", "--format=%B---COMMIT-BOUNDARY---", f"{base_sha}..{head_sha}"],
        capture_output=True,
        text=True,
        check=True,
    )
    messages = result.stdout.split("---COMMIT-BOUNDARY---")
    return [m.strip() for m in messages if m.strip()]


def has_ai_coauthor(message: str) -> bool:
    """Check if message has a Co-Authored-By trailer with a known AI tool."""
    coauthor_pattern = re.compile(r"Co-Authored-By:s*(.+?)s*<(.+?)>", re.IGNORECASE)
    for match in coauthor_pattern.finditer(message):
        name, email = match.group(1), match.group(2)
        # Check email patterns
        for pattern in AI_TOOL_PATTERNS:
            if re.search(pattern, email, re.IGNORECASE):
                return True
        # Check name patterns
        for pattern in AI_TOOL_NAMES:
            if re.search(pattern, name, re.IGNORECASE):
                return True
    return False


def has_ai_model_line(message: str) -> bool:
    """Check if message has an 'AI: <model>' line."""
    return bool(re.search(r"^AI:s*S+", message, re.MULTILINE | re.IGNORECASE))


def main() -> int:
    if len(sys.argv) != 3:
        print("Usage: check_ai_attribution.py <base-sha> <head-sha>")
        return 1

    base_sha, head_sha = sys.argv[1], sys.argv[2]
    messages = get_commit_messages(base_sha, head_sha)

    errors = 0
    for msg in messages:
        short_msg = msg.split("
")[0][:72]
        has_coauthor = has_ai_coauthor(msg)
        has_model = has_ai_model_line(msg)

        if has_coauthor and not has_model:
            print(f"ERROR: Commit has AI Co-Author but no 'AI: <model>' line: {short_msg}")
            errors += 1
        elif has_model and not has_coauthor:
            print(f"ERROR: Commit has 'AI: <model>' line but no AI Co-Authored-By: {short_msg}")
            errors += 1

    if errors > 0:
        print(f"
{errors} AI attribution error(s) found. See EG-GIT-21.")
        return 1

    print("AI attribution check passed (EG-GIT-21).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
