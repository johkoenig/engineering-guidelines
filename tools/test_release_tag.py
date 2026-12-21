# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors

"""Tests for fail-closed, exact-commit release tagging."""

import base64
from contextlib import redirect_stdout
import io
import json
from pathlib import Path
import re
import subprocess
import sys
import unittest
from unittest.mock import patch

import release_tag

COMMIT = "1" * 40
OTHER_COMMIT = "2" * 40
ANNOTATED_TAG_SHA = "a" * 40
TAG = "v1.2.3"
REPOSITORY = "example/project"
REPOSITORY_ROOT = Path(__file__).resolve().parents[1]


def content_response(content: str) -> dict[str, str]:
    """Build a synthetic GitHub contents API response."""
    return {"encoding": "base64", "content": base64.b64encode(content.encode("utf-8")).decode("ascii")}


def make_release(target: str = COMMIT, draft: bool = True) -> dict[str, object]:
    """Build a synthetic GitHub release with the requested target and state."""
    return {"tag_name": TAG, "target_commitish": target, "draft": draft}


def api_result(status: int, returncode: int = 0) -> subprocess.CompletedProcess[str]:
    """Build a synthetic gh api result with an HTTP status and empty object."""
    return subprocess.CompletedProcess(
        args=["gh"],
        returncode=returncode,
        stdout=f"HTTP/2 {status}\r\n\r\n{{}}",
        stderr="synthetic diagnostic",
    )


class FakeGitHub:
    """Route release API calls to synthetic in-memory repository state."""

    def __init__(
        self,
        tag_commit: str | None,
        release: object,
        plugin_version: str = "1.2.3",
        tag_type: str = "commit",
    ) -> None:
        """Initialize tag, release, and plugin state without network access."""
        self.tag_commit = tag_commit
        self.release = release
        self.plugin_version = plugin_version
        self.tag_type = tag_type
        self.calls = []

    def api_json(
        self,
        endpoint: str,
        method: str = "GET",
        fields: dict[str, str] | None = None,
        allow_not_found: bool = False,
    ) -> object:
        """Return synthetic responses and record every attempted API call."""
        self.calls.append((method, endpoint, fields))
        prefix = f"repos/{REPOSITORY}"
        if endpoint == f"{prefix}/commits/{COMMIT}":
            return {"sha": COMMIT}
        if endpoint.startswith(f"{prefix}/contents/"):
            path = endpoint.split("/contents/", 1)[1].split("?", 1)[0]
            files = {
                ".guidelines-version": TAG,
                "plugins/engineering-guidelines/plugin.json": json.dumps({"version": self.plugin_version}),
                "CHANGELOG.md": "## [1.2.3] - 2026-12-21",
            }
            if path not in files:
                raise AssertionError(f"Unexpected file path: {path}")
            return content_response(files[path])
        if endpoint == f"{prefix}/git/ref/tags/{TAG}":
            if self.tag_commit is None:
                return None
            if self.tag_type == "tag":
                return {"object": {"sha": ANNOTATED_TAG_SHA, "type": "tag"}}
            return {"object": {"sha": self.tag_commit, "type": "commit"}}
        if endpoint == f"{prefix}/git/tags/{ANNOTATED_TAG_SHA}":
            return {"object": {"sha": self.tag_commit, "type": "commit"}}
        if endpoint == f"{prefix}/releases?per_page=100&page=1":
            return [self.release] if isinstance(self.release, dict) else []
        if endpoint == f"{prefix}/git/refs" and method == "POST" and fields is not None:
            self.tag_commit = fields["sha"]
            self.tag_type = "commit"
            return {"ref": fields["ref"], "object": {"sha": self.tag_commit, "type": "commit"}}
        raise AssertionError(f"Unexpected API call: {method} {endpoint}")


class ReleaseTagTests(unittest.TestCase):
    """Exercise metadata validation and fail-closed tag lifecycle behavior."""

    def run_main(self, fake: FakeGitHub) -> int:
        """Run the command entry point against a synthetic GitHub API."""
        arguments = ["release_tag.py", "--repository", REPOSITORY, "--tag", TAG, "--commit", COMMIT]
        with (
            patch.object(release_tag, "api_json", side_effect=fake.api_json),
            patch.object(sys, "argv", arguments),
            redirect_stdout(io.StringIO()),
        ):
            return release_tag.main()

    def test_metadata_validation_accepts_semver_variants(self) -> None:
        """Stable, pre-release, and build-suffixed SemVer tags are supported."""
        for tag in (TAG, "v1.2.3-rc.1", "v1.2.3+build.5"):
            with self.subTest(tag=tag):
                version = tag[1:]
                release_tag.validate_metadata(
                    tag,
                    version,
                    tag,
                    json.dumps({"version": version}),
                    f"## [{version}] - 2026-12-21",
                )

    def test_metadata_mismatches_fail(self) -> None:
        """Version-file, plugin, changelog, and date mismatches are blocking."""
        valid = {
            "tag": TAG,
            "version": "1.2.3",
            "guidelines_version": TAG,
            "plugin_metadata": json.dumps({"version": "1.2.3"}),
            "changelog": "## [1.2.3] - 2026-12-21",
        }
        invalid_values = (
            ("guidelines_version", "v1.2.4"),
            ("plugin_metadata", json.dumps({"version": "1.2.4"})),
            ("changelog", "## [1.2.4] - 2026-12-21"),
            ("changelog", "## [1.2.3] - 2026-02-30"),
        )
        for key, value in invalid_values:
            with self.subTest(key=key, value=value):
                with self.assertRaises(release_tag.ReleaseError):
                    release_tag.validate_metadata(**(valid | {key: value}))

    def test_invalid_tags_fail(self) -> None:
        """Malformed and non-SemVer tag names are rejected."""
        for tag in ("1.2.3", "v1.2", "v01.2.3", "v1.2.3-01", "v1.2.3+"):
            with self.subTest(tag=tag):
                with self.assertRaises(release_tag.ReleaseError):
                    release_tag.parse_tag(tag)

    def test_http_response_parser_reads_status_and_body(self) -> None:
        """The API wrapper parses status and JSON body without exposing headers."""
        status, body = release_tag.parse_http_response('HTTP/2 200\r\ncontent-type: application/json\r\n\r\n{"ok":true}')
        self.assertEqual(200, status)
        self.assertEqual({"ok": True}, json.loads(body))

    def test_api_json_handles_not_found_and_conflict(self) -> None:
        """HTTP 404 is optional and HTTP 422 always fails without raw diagnostics."""
        with patch.object(release_tag.subprocess, "run", return_value=api_result(404, returncode=1)):
            self.assertIsNone(release_tag.api_json("repos/example/project/missing", allow_not_found=True))
            with self.assertRaises(release_tag.ReleaseError):
                release_tag.api_json("repos/example/project/missing")
        with patch.object(release_tag.subprocess, "run", return_value=api_result(422, returncode=1)):
            with self.assertRaises(release_tag.ReleaseError) as caught:
                release_tag.api_json("repos/example/project/git/refs", method="POST")
        self.assertNotIn("synthetic diagnostic", str(caught.exception))

    def test_release_lookup_paginates_and_includes_drafts(self) -> None:
        """Release lookup follows pagination and returns a matching draft."""
        first_page = [{} for _ in range(100)]
        with patch.object(release_tag, "api_json", side_effect=[first_page, [make_release()]]) as api:
            release = release_tag.get_release(REPOSITORY, TAG)
        self.assertEqual(TAG, release["tag_name"])
        self.assertEqual(2, api.call_count)

    def test_successful_run_creates_the_exact_commit_tag(self) -> None:
        """A validated draft release receives one lightweight exact-commit tag."""
        fake = FakeGitHub(None, make_release())
        self.assertEqual(0, self.run_main(fake))
        self.assertEqual(COMMIT, fake.tag_commit)
        posts = [call for call in fake.calls if call[0] == "POST"]
        self.assertEqual(1, len(posts))
        self.assertEqual({"ref": f"refs/tags/{TAG}", "sha": COMMIT}, posts[0][2])

    def test_existing_correct_tag_is_idempotent(self) -> None:
        """A correct tag and published release pass without another write."""
        fake = FakeGitHub(COMMIT, make_release(target="main", draft=False))
        self.assertEqual(0, self.run_main(fake))
        self.assertFalse(any(call[0] == "POST" for call in fake.calls))

    def test_existing_annotated_tag_is_idempotent(self) -> None:
        """An annotated tag resolving to the exact commit is also accepted."""
        fake = FakeGitHub(COMMIT, make_release(target="main", draft=False), tag_type="tag")
        self.assertEqual(0, self.run_main(fake))
        self.assertFalse(any(call[0] == "POST" for call in fake.calls))

    def test_conflicting_tag_fails_without_write(self) -> None:
        """A tag on another commit blocks the run before any write."""
        fake = FakeGitHub(OTHER_COMMIT, make_release())
        self.assertEqual(1, self.run_main(fake))
        self.assertFalse(any(call[0] == "POST" for call in fake.calls))

    def test_missing_release_fails_without_write(self) -> None:
        """A missing GitHub release blocks tag creation."""
        fake = FakeGitHub(None, None)
        self.assertEqual(1, self.run_main(fake))
        self.assertFalse(any(call[0] == "POST" for call in fake.calls))

    def test_existing_tag_with_missing_release_fails(self) -> None:
        """An existing tag does not substitute for the required GitHub release."""
        fake = FakeGitHub(COMMIT, None)
        self.assertEqual(1, self.run_main(fake))
        self.assertFalse(any(call[0] == "POST" for call in fake.calls))

    def test_release_target_mismatch_fails_without_write(self) -> None:
        """A draft release targeting another commit blocks tag creation."""
        fake = FakeGitHub(None, make_release(target=OTHER_COMMIT))
        self.assertEqual(1, self.run_main(fake))
        self.assertFalse(any(call[0] == "POST" for call in fake.calls))

    def test_metadata_mismatch_fails_without_write(self) -> None:
        """Conflicting version metadata blocks the run before tag creation."""
        fake = FakeGitHub(None, make_release(), plugin_version="1.2.4")
        self.assertEqual(1, self.run_main(fake))
        self.assertFalse(any(call[0] == "POST" for call in fake.calls))


class ReleaseWorkflowContractTests(unittest.TestCase):
    """Keep the manual trigger, least privilege, and test wiring enforceable."""

    def test_workflow_is_manual_pinned_and_least_privilege(self) -> None:
        """Only manual dispatch can tag, and every action uses a full SHA."""
        workflow = (REPOSITORY_ROOT / ".github" / "workflows" / "release-tag.yml").read_text(encoding="utf-8")
        self.assertIn("workflow_dispatch:", workflow)
        self.assertNotIn("\n  push:", workflow)
        self.assertNotIn("\n  pull_request:", workflow)
        self.assertIn("permissions:\n  contents: read", workflow)
        self.assertIn("    permissions:\n      contents: write", workflow)
        action_refs = re.findall(r"uses:\s*(\S+)", workflow)
        self.assertEqual(2, len(action_refs))
        for action_ref in action_refs:
            self.assertRegex(action_ref, r"@[0-9a-f]{40}$")
        self.assertIn("python3 tools/release_tag.py", workflow)

    def test_dispatch_inputs_are_passed_through_environment(self) -> None:
        """Dispatch values reach the shell only through quoted environment variables."""
        workflow = (REPOSITORY_ROOT / ".github" / "workflows" / "release-tag.yml").read_text(encoding="utf-8")
        self.assertIn("          RELEASE_REPOSITORY: ${{ github.repository }}", workflow)
        self.assertIn("          RELEASE_TAG: ${{ inputs.tag }}", workflow)
        self.assertIn("          RELEASE_COMMIT: ${{ inputs.commit }}", workflow)
        run_script = workflow.split("        run: >-\n", 1)[1]
        self.assertNotIn("${{", run_script)
        self.assertIn('--repository "$RELEASE_REPOSITORY"', run_script)
        self.assertIn('--tag "$RELEASE_TAG"', run_script)
        self.assertIn('--commit "$RELEASE_COMMIT"', run_script)

    def test_ci_runs_release_tool_tests(self) -> None:
        """The main CI workflow executes the release tool unit tests."""
        workflow = (REPOSITORY_ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
        self.assertIn("python3 -m unittest discover -s tools -p 'test_*.py'", workflow)


if __name__ == "__main__":
    unittest.main()
