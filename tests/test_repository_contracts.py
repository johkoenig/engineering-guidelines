# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors

"""Repository-contract tests for issue metadata and branch enforcement."""

from pathlib import Path
import unittest

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]


def read_frontmatter(path: Path) -> dict[str, str]:
    """Read simple scalar frontmatter fields from an issue template.

    Args:
        path (Path): Issue template file whose frontmatter is read.

    Returns:
        dict[str, str]: Frontmatter fields mapped from key to value.

    Raises:
        ValueError: When the file has no valid frontmatter block.
    """
    parts = path.read_text(encoding="utf-8").split("---", 2)
    if len(parts) != 3:
        raise ValueError(f"Invalid frontmatter: {path}")
    fields = {}
    for line in parts[1].splitlines():
        if ": " in line:
            key, value = line.split(": ", 1)
            fields[key] = value
    return fields


class RepositoryContractTests(unittest.TestCase):
    """Keep templates, workflows, and CI aligned with the metadata rules.

    Attributes:
        REQUIRED_FILES (tuple[str, ...]): Repository files that must exist.
    """

    REQUIRED_FILES: tuple[str, ...] = (
        "LICENSE",
        "CONTRIBUTING.md",
        "AGENTS.md",
        "README.md",
        "AUTHORS.md",
        "THIRD-PARTY-LICENSES.md",
        "SECURITY.md",
        ".github/PULL_REQUEST_TEMPLATE.md",
        ".github/ISSUE_TEMPLATE",
        ".github/dependabot.yml",
    )

    def test_required_files_exist(self) -> None:
        """Required repository files exist (EG-LAW-10, EG-LAW-20, EG-LAW-21, EG-SEC-30, EG-SEC-31, EG-DOC-20, EG-DEV-51)."""
        for relative in self.REQUIRED_FILES:
            with self.subTest(file=relative):
                self.assertTrue(
                    (REPOSITORY_ROOT / relative).exists(),
                    f"missing required file: {relative}",
                )

    def test_pull_request_template_has_no_agent_only_details(self) -> None:
        """PR templates keep agent-only and private material out of the public body (#202)."""
        for prefix in (REPOSITORY_ROOT, REPOSITORY_ROOT / "template"):
            template = (prefix / ".github" / "PULL_REQUEST_TEMPLATE.md").read_text(encoding="utf-8")
            with self.subTest(prefix=prefix):
                self.assertNotIn("<details", template)
                self.assertNotIn("Agent-only details", template)
                self.assertNotIn("collapsed in a `details` block", template)
                self.assertIn("prompts, plans, tool logs, private references", template)

    def test_eg_dev11_version_terminology_is_exact(self) -> None:
        """EG-DEV-11 distinguishes numeric prerelease identifiers, `+` build metadata, and PEP 440 development serials (#204, VER-06).

        The asserted phrases sit at the start of their bullets so the mdformat wrap (160) cannot split them across lines.
        """
        rule = (REPOSITORY_ROOT / "rules" / "EG-DEV-11.md").read_text(encoding="utf-8")
        for phrase in (
            "numeric prerelease identifiers",
            "are not build metadata",
            "build metadata appears only after",
            "development serial",
            "MAJOR.MINOR.PATCH",
            "suffix-less",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, rule)

    def test_dependabot_is_weekly_and_grouped(self) -> None:
        """Dependabot runs at least weekly and groups updates per ecosystem (EG-SEC-31)."""
        config = (REPOSITORY_ROOT / ".github" / "dependabot.yml").read_text(encoding="utf-8")
        self.assertIn("interval: weekly", config)
        self.assertIn("groups:", config)

    def test_dependabot_watches_template_workflows(self) -> None:
        """Dependabot keeps the template action pins current as well (EG-SEC-31, #129)."""
        config = (REPOSITORY_ROOT / ".github" / "dependabot.yml").read_text(encoding="utf-8")
        self.assertIn('directory: "/template/.github/workflows"', config)

    def test_template_action_pins_match_root(self) -> None:
        """Template workflows use the same action pins as root workflows (EG-SEC-21, #129)."""
        import re

        pin_pattern = re.compile(r"uses:\s*(\S+@[0-9a-f]{40})")
        root_pins = set()
        for name in ("eg-pipeline.yml", "eg-pr-metadata.yml", "eg-issue-metadata.yaml", "eg-release-tag.yml"):
            path = REPOSITORY_ROOT / ".github" / "workflows" / name
            if path.exists():
                root_pins.update(pin_pattern.findall(path.read_text(encoding="utf-8")))
        for name in ("eg-pipeline.yml", "eg-pr-metadata.yml", "eg-issue-metadata.yaml"):
            template_path = REPOSITORY_ROOT / "template" / ".github" / "workflows" / name
            template_pins = set(pin_pattern.findall(template_path.read_text(encoding="utf-8")))
            for pin in template_pins:
                action = pin.split("@")[0]
                root_pin = next((p for p in root_pins if p.startswith(action + "@")), None)
                self.assertIsNotNone(root_pin, f"template action {action} has no root counterpart")
                self.assertEqual(root_pin, pin, f"template pin for {action} drifts from root")

    def test_issue_templates_set_native_types_and_labels(self) -> None:
        """Root and template copies declare the expected independent metadata."""
        expected = {
            "bug_report.md": ("Bug", "[bug]"),
            "feature_request.md": ("Feature", "[enhancement]"),
            "documentation_task.md": ("Task", "[documentation]"),
        }
        directories = (
            REPOSITORY_ROOT / ".github" / "ISSUE_TEMPLATE",
            REPOSITORY_ROOT / "template" / ".github" / "ISSUE_TEMPLATE",
        )
        for directory in directories:
            for filename, (issue_type, labels) in expected.items():
                with self.subTest(directory=directory, filename=filename):
                    fields = read_frontmatter(directory / filename)
                    self.assertEqual(issue_type, fields.get("type"))
                    self.assertEqual(labels, fields.get("labels"))

    def test_issue_templates_declare_about(self) -> None:
        """Root and template copies declare the GitHub-required about field."""
        expected = {
            "bug_report.md": "Report a bug",
            "feature_request.md": "Suggest a feature",
            "documentation_task.md": "Plan a documentation-only task",
        }
        directories = (
            REPOSITORY_ROOT / ".github" / "ISSUE_TEMPLATE",
            REPOSITORY_ROOT / "template" / ".github" / "ISSUE_TEMPLATE",
        )
        for directory in directories:
            for filename, about in expected.items():
                with self.subTest(directory=directory, filename=filename):
                    fields = read_frontmatter(directory / filename)
                    self.assertEqual(about, fields.get("about"))

    def test_metadata_workflow_covers_type_and_label_changes(self) -> None:
        """Issue triage and PR metadata validation cover the relevant events."""
        issue_workflow = (REPOSITORY_ROOT / ".github" / "workflows" / "eg-issue-metadata.yaml").read_text(encoding="utf-8")
        self.assertIn("types: [opened, edited, labeled, unlabeled, typed, untyped]", issue_workflow)
        self.assertIn("run: python3 .github/workflows/tools/issue_triage_bot.py", issue_workflow)
        self.assertIn("TRIAGE_DELAY_SECONDS", issue_workflow)
        self.assertIn("issue-triage-", issue_workflow)
        self.assertIn("name: EG Issue Metadata", issue_workflow)
        self.assertIn("cancel-in-progress: true", issue_workflow)
        # Template mirrors the same workflow architecture.
        template_issue = (
            REPOSITORY_ROOT / "template" / ".github" / "workflows" / "eg-issue-metadata.yaml"
        ).read_text(encoding="utf-8")
        self.assertIn("types: [opened, edited, labeled, unlabeled, typed, untyped]", template_issue)
        self.assertIn("run: python3 .github/workflows/tools/issue_triage_bot.py", template_issue)
        self.assertIn("TRIAGE_DELAY_SECONDS", template_issue)
        self.assertIn("name: EG Issue Metadata", template_issue)
        self.assertIn("cancel-in-progress: true", template_issue)

    def test_pr_metadata_runs_in_dedicated_workflow(self) -> None:
        """Root and template gate PR metadata in eg-pr-metadata.yml, not in eg-pipeline.yml (EG-DEV-30, EG-DEV-31, #163)."""
        import yaml

        for prefix in (REPOSITORY_ROOT, REPOSITORY_ROOT / "template"):
            with self.subTest(prefix=prefix):
                metadata = (prefix / ".github" / "workflows" / "eg-pr-metadata.yml").read_text(encoding="utf-8")
                self.assertIn("name: EG PR Metadata", metadata)
                self.assertIn("types: [opened, synchronize, reopened, labeled, unlabeled]", metadata)
                self.assertIn("run: python3 .github/workflows/tools/check_item_metadata.py", metadata)
                self.assertIn("run: python3 .github/workflows/tools/check_pr_issue_ref.py", metadata)
                self.assertIn("ITEM_SETTLE_DELAY_SECONDS", metadata)
                self.assertIn('name: "DEV-31: PR labels are set"', metadata)
                self.assertIn('name: "DEV-30: pull requests reference issues"', metadata)
                self.assertIn('name: "DEV-50: metadata checks are green before merge"', metadata)
                self.assertIn("if: always()", metadata)
                self.assertIn("needs: [pr-metadata, pr-issue-ref]", metadata)
                # Least-privilege permissions on both metadata jobs (AC-6).
                document = yaml.safe_load(metadata)
                jobs = document["jobs"]
                for job_id in ("pr-metadata", "pr-issue-ref"):
                    self.assertEqual({"contents": "read", "pull-requests": "read"}, jobs[job_id].get("permissions"))
                # Isolated per-pull-request concurrency without cancellation (AC-8).
                self.assertIn("group: eg-metadata-${{ github.event.pull_request.number }}", metadata)
                self.assertIn("cancel-in-progress: false", metadata)
                # Metadata jobs and scripts are removed from eg-pipeline.yml (AC-6).
                full_ci = (prefix / ".github" / "workflows" / "eg-pipeline.yml").read_text(encoding="utf-8")
                self.assertNotIn("check_item_metadata.py", full_ci)
                self.assertNotIn("check_pr_issue_ref.py", full_ci)
                self.assertNotIn("  pr-metadata:", full_ci)
                self.assertNotIn("  pr-issue-ref:", full_ci)
                self.assertNotIn("ITEM_SETTLE_DELAY_SECONDS", full_ci)
                self.assertIn("types: [opened, synchronize, reopened]", full_ci)

    def test_labeled_and_unlabeled_trigger_only_the_metadata_workflow(self) -> None:
        """Pull request label events start only EG PR Metadata, never the full EG pipeline (AC-8)."""
        import yaml

        for prefix in (REPOSITORY_ROOT, REPOSITORY_ROOT / "template"):
            workflows = prefix / ".github" / "workflows"
            for path in sorted(workflows.glob("*.yml")) + sorted(workflows.glob("*.yaml")):
                with self.subTest(prefix=prefix, workflow=path.name):
                    document = yaml.safe_load(path.read_text(encoding="utf-8"))
                    triggers = document.get("on", document.get(True))
                    pull_request = triggers.get("pull_request") if isinstance(triggers, dict) else None
                    types = pull_request.get("types") if isinstance(pull_request, dict) else None
                    if path.name == "eg-pr-metadata.yml":
                        if not isinstance(types, list):
                            self.fail("eg-pr-metadata.yml must declare pull request trigger types")
                        self.assertIn("labeled", types)
                        self.assertIn("unlabeled", types)
                    elif isinstance(types, list):
                        self.assertNotIn("labeled", types, f"{path.name} must not trigger on pull request label events")
                        self.assertNotIn("unlabeled", types, f"{path.name} must not trigger on pull request label events")

    def test_ci_runs_branch_and_tool_checks(self) -> None:
        """Root and template CI execute the branch check; root CI runs tool tests."""
        root_ci = (REPOSITORY_ROOT / ".github" / "workflows" / "eg-pipeline.yml").read_text(encoding="utf-8")
        template_ci = (REPOSITORY_ROOT / "template" / ".github" / "workflows" / "eg-pipeline.yml").read_text(encoding="utf-8")
        self.assertIn("python3 .github/workflows/tools/check_branch_name.py", root_ci)
        self.assertIn("python3 .github/workflows/tools/check_branch_name.py", template_ci)
        self.assertIn("python3 -m unittest discover -s tests -p 'test_*.py'", root_ci)

    def test_template_ci_runs_generic_gates(self) -> None:
        """Template CI runs the generic gates root has (EG-SEC-21, EG-SEC-22, #129)."""
        template_ci = (REPOSITORY_ROOT / "template" / ".github" / "workflows" / "eg-pipeline.yml").read_text(encoding="utf-8")
        self.assertIn("python3 .github/workflows/tools/check_action_pins.py", template_ci)
        self.assertIn("python3 .github/workflows/tools/check_workflow_hygiene.py --check permissions", template_ci)
        self.assertIn("python3 .github/workflows/tools/check_spdx_headers.py", template_ci)
        self.assertIn("python3 .github/workflows/tools/check_doc_links.py", template_ci)
        self.assertIn("python3 .github/workflows/tools/check_pinned_installs.py", template_ci)
        self.assertIn("python3 .github/workflows/tools/check_third_party_licenses.py", template_ci)
        self.assertIn("python3 .github/workflows/tools/check_dependency_audit.py", template_ci)
        self.assertIn("python3 .github/workflows/tools/check_secrets.py", template_ci)
        self.assertIn("python3 .github/workflows/tools/check_authors.py", template_ci)
        self.assertIn("python3 .github/workflows/tools/check_authorship.py", template_ci)
        self.assertIn("python3 .github/workflows/tools/check_strict_typing.py", template_ci)
        self.assertIn("python3 .github/workflows/tools/check_docstrings.py", template_ci)
        self.assertIn("python3 .github/workflows/tools/check_changelog.py", template_ci)
        self.assertIn("python3 .github/workflows/tools/check_ai_attribution.py", template_ci)
        self.assertIn("python3 .github/workflows/tools/check_eg_config.py", template_ci)

    def test_every_tool_module_has_tests(self) -> None:
        """Every tool module in .github/workflows/tools has a matching tests/test_* module (EG-COD-11, #130)."""
        tools_dir = REPOSITORY_ROOT / ".github" / "workflows" / "tools"
        test_dir = REPOSITORY_ROOT / "tests"
        self.assertTrue(tools_dir.is_dir(), "missing standard tools directory (EG-COD-11)")
        self.assertTrue(test_dir.is_dir(), "missing standard tests directory (EG-COD-11)")
        modules = {
            path.stem
            for path in tools_dir.glob("*.py")
            if not path.stem.startswith("test_") and path.stem != "__init__"
        }
        tests = {path.stem for path in test_dir.glob("test_*.py")}
        self.assertTrue(modules, "no tool modules found in .github/workflows/tools (EG-COD-11)")
        for module in sorted(modules):
            self.assertIn(
                f"test_{module}",
                tests,
                f"tools/{module}.py has no matching tests/test_{module}.py (EG-COD-11)",
            )

    def test_github_workflows_are_test_free(self) -> None:
        """No test modules below .github; contract tests live in top-level tests/ (EG-COD-11)."""
        leftovers = sorted((REPOSITORY_ROOT / ".github").rglob("test_*.py"))
        self.assertEqual([], leftovers)

    def test_aggregate_gates_are_event_aware(self) -> None:
        """Root aggregates evaluate needs event-aware; the push allowlist matches the actual pull-request-only jobs (EG-DEV-50, #185)."""
        import yaml

        workflows = REPOSITORY_ROOT / ".github" / "workflows"
        full_ci = yaml.safe_load((workflows / "eg-pipeline.yml").read_text(encoding="utf-8"))
        jobs = full_ci["jobs"]
        pull_request_only = {
            job_id for job_id, job in jobs.items() if job.get("if") == "github.event_name == 'pull_request'"
        }
        aggregate = jobs["eg"]
        self.assertEqual("DEV-50: all checks are green before merge", aggregate["name"])
        self.assertEqual(set(jobs) - {"eg"}, set(aggregate["needs"]), "eg aggregate needs must cover every other job")
        gate_step = next(step for step in aggregate["steps"] if step.get("run", "").endswith("check_aggregate_gate.py"))
        allowlist = gate_step["env"]["PR_ONLY_JOB_IDS"]
        self.assertEqual(pull_request_only, {job_id.strip() for job_id in allowlist.split(",") if job_id.strip()})
        self.assertEqual("${{ github.event_name }}", gate_step["env"]["EVENT_NAME"])

        metadata_ci = yaml.safe_load((workflows / "eg-pr-metadata.yml").read_text(encoding="utf-8"))
        triggers = metadata_ci.get("on", metadata_ci.get(True))
        self.assertNotIn("push", triggers, "eg-pr-metadata.yml must not gain a push trigger")
        metadata_jobs = metadata_ci["jobs"]
        metadata_aggregate = metadata_jobs["metadata"]
        self.assertEqual("DEV-50: metadata checks are green before merge", metadata_aggregate["name"])
        self.assertEqual(["pr-metadata", "pr-issue-ref"], metadata_aggregate["needs"])
        metadata_step = next(step for step in metadata_aggregate["steps"] if step.get("run", "").endswith("check_aggregate_gate.py"))
        self.assertFalse(metadata_step["env"]["PR_ONLY_JOB_IDS"].strip(), "metadata gate must not allowlist skips")


if __name__ == "__main__":
    unittest.main()
