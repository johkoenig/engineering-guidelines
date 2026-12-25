# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors
"""Tests for .github/workflows/tools/check_pr_issue_ref.py (EG-DEV-30)."""

import io
import json
import os
import time
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import support  # noqa: F401  # puts .github/workflows/tools on sys.path for tool imports
import item_event
from check_pr_issue_ref import main, validate_pull_request


def make_pr(body: str | None, login: str = "johkoenig") -> dict[str, object]:
    """Build a synthetic pull request payload.

    Args:
        body (str | None): Pull request body text, or None for a missing body.
        login (str): GitHub login of the pull request author.

    Returns:
        dict[str, object]: Synthetic payload with `body` and `user` keys.
    """
    return {"body": body, "user": {"login": login}}


class ValidatePullRequestTests(unittest.TestCase):
    """Issue reference required, dependabot exempt."""

    def test_closes_keyword_passes(self) -> None:
        self.assertEqual([], validate_pull_request(make_pr("Closes #42")))

    def test_multiple_references_pass(self) -> None:
        self.assertEqual([], validate_pull_request(make_pr("Refs #1 and fixes #2")))

    def test_issue_url_passes(self) -> None:
        self.assertEqual([], validate_pull_request(make_pr("See https://github.com/o/r/issues/42")))

    def test_missing_reference_fails(self) -> None:
        errors = validate_pull_request(make_pr("No issue here"))
        self.assertTrue(any("must reference an issue" in error for error in errors))

    def test_empty_body_fails(self) -> None:
        self.assertTrue(validate_pull_request(make_pr(None)))
        self.assertTrue(validate_pull_request(make_pr("")))

    def test_dependabot_actor_is_exempt(self) -> None:
        self.assertEqual([], validate_pull_request(make_pr("Bumps x from 1 to 2", login="dependabot[bot]")))

    def test_other_bots_are_not_exempt(self) -> None:
        errors = validate_pull_request(make_pr("no ref", login="somebot[bot]"))
        self.assertTrue(errors)


class MainTests(unittest.TestCase):
    """The CLI reads and validates the event payload."""

    def run_event(self, payload: object) -> tuple[int, str]:
        """Run main() against a synthetic event payload written to a temporary file.

        Args:
            payload (object): Event payload to serialize as JSON into GITHUB_EVENT_PATH.

        Returns:
            tuple[int, str]: Exit code of main() and its captured stdout.
        """
        with TemporaryDirectory() as directory:
            event_path = Path(directory) / "event.json"
            event_path.write_text(json.dumps(payload), encoding="utf-8")
            output = io.StringIO()
            with patch.dict(os.environ, {"GITHUB_EVENT_PATH": str(event_path)}), redirect_stdout(output):
                code = main()
            return code, output.getvalue()

    def test_valid_pull_request_passes(self) -> None:
        code, _ = self.run_event({"pull_request": make_pr("Closes #42")})
        self.assertEqual(code, 0)

    def test_invalid_pull_request_fails(self) -> None:
        code, out = self.run_event({"pull_request": make_pr("no reference")})
        self.assertEqual(code, 1)
        self.assertIn("must reference an issue", out)

    def test_dependabot_event_passes(self) -> None:
        code, _ = self.run_event({"pull_request": make_pr("Bumps y", login="dependabot[bot]")})
        self.assertEqual(code, 0)

    def test_missing_event_path(self) -> None:
        with patch.dict(os.environ, {}, clear=True), redirect_stdout(io.StringIO()):
            self.assertEqual(2, main())

    def test_malformed_event(self) -> None:
        with TemporaryDirectory() as directory:
            event_path = Path(directory) / "event.json"
            event_path.write_text("{", encoding="utf-8")
            with patch.dict(os.environ, {"GITHUB_EVENT_PATH": str(event_path)}), redirect_stdout(io.StringIO()):
                self.assertEqual(2, main())

    def test_event_without_pull_request(self) -> None:
        code, _ = self.run_event({"issue": {"number": 1}})
        self.assertEqual(code, 2)


    def run_settled_event(self, action: str, snapshot_body: str, fresh_body: str) -> tuple[int, list[float]]:
        """Run main() on an event with a mocked re-fetch of the pull request body.

        Args:
            action (str): GitHub event action.
            snapshot_body (str): Body in the event snapshot.
            fresh_body (str): Body returned by the mocked re-fetch.

        Returns:
            tuple[int, list[float]]: Exit code of main() and the requested sleeps.
        """
        with TemporaryDirectory() as directory:
            event_path = Path(directory) / "event.json"
            pr = make_pr(snapshot_body)
            pr["number"] = 42
            event_path.write_text(json.dumps({"action": action, "pull_request": pr}), encoding="utf-8")
            env = {
                "GITHUB_EVENT_PATH": str(event_path),
                "ITEM_SETTLE_DELAY_SECONDS": "30",
                "GITHUB_TOKEN": "fake",
                "GITHUB_REPOSITORY": "owner/repo",
            }
            sleeps: list[float] = []
            with (
                patch.dict(os.environ, env, clear=True),
                patch.object(time, "sleep", side_effect=lambda seconds: sleeps.append(seconds)),
                patch.object(item_event, "fetch_pull_request", return_value=make_pr(fresh_body)),
                redirect_stdout(io.StringIO()),
            ):
                code = main()
            return code, sleeps

    def test_opened_event_uses_fresh_body(self) -> None:
        """An issue reference added right after opening wins over the snapshot."""
        code, sleeps = self.run_settled_event("opened", "no reference", "Closes #42")
        self.assertEqual(0, code)
        self.assertEqual([30.0], sleeps)

    def test_opened_event_fresh_body_can_fail(self) -> None:
        """A fresh body without reference fails even when the snapshot had one."""
        code, _ = self.run_settled_event("opened", "Closes #42", "no reference")
        self.assertEqual(1, code)

    def test_synchronize_uses_snapshot(self) -> None:
        """Non-opened actions validate the snapshot without sleeping."""
        code, sleeps = self.run_settled_event("synchronize", "no reference", "Closes #42")
        self.assertEqual(1, code)
        self.assertEqual([], sleeps)

    def test_api_failure_fails_closed(self) -> None:
        """A failing re-fetch is a blocking error (exit code 2)."""
        with TemporaryDirectory() as directory:
            event_path = Path(directory) / "event.json"
            pr = make_pr("Closes #42")
            pr["number"] = 42
            event_path.write_text(json.dumps({"action": "opened", "pull_request": pr}), encoding="utf-8")
            env = {
                "GITHUB_EVENT_PATH": str(event_path),
                "ITEM_SETTLE_DELAY_SECONDS": "30",
                "GITHUB_TOKEN": "fake",
                "GITHUB_REPOSITORY": "owner/repo",
            }
            with (
                patch.dict(os.environ, env, clear=True),
                patch.object(time, "sleep"),
                patch.object(item_event, "fetch_pull_request", side_effect=RuntimeError("boom")),
                redirect_stdout(io.StringIO()),
            ):
                self.assertEqual(2, main())


if __name__ == "__main__":
    unittest.main()
