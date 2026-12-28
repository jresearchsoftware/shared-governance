#!/usr/bin/env python3
"""Check the producer's native Codex role definitions and local routes."""

from pathlib import Path
import re
import tomllib
import unittest

ROOT = Path(__file__).resolve().parents[1]
GUIDE = "docs/native.md"
ROLES = {"architect", "bigboss", "coordinator", "developer", "project_manager", "reviewer"}
ROLE_FIELDS = {"name", "description", "developer_instructions"}


def check_route(role, instructions, guide):
    anchor = role.replace("_", "-")
    routes = re.findall(rf"(?<![\w./]){re.escape(GUIDE)}#([\w-]+)", instructions)
    if anchor not in routes:
        raise ValueError(f"{role} must reference {GUIDE}#{anchor}")

    # Role headings use plain titles. Ignore headings in fenced examples.
    prose = re.sub(r"^```[^\n]*\n.*?^```[ \t]*$", "", guide, flags=re.M | re.S)
    headings = re.findall(r"^#{1,6}[ \t]+(.+)$", prose, flags=re.M)
    anchors = {heading.strip().lower().replace(" ", "-") for heading in headings}
    if anchor not in anchors:
        raise ValueError(f"{GUIDE} is missing the heading for #{anchor}")


class NativeRoles(unittest.TestCase):
    def test_six_distinct_project_roles_route_to_their_guide_headings(self):
        files = {path.stem: path for path in (ROOT / ".codex/agents").glob("*.toml")}
        self.assertEqual(set(files), ROLES)
        guide = (ROOT / GUIDE).read_text(encoding="utf-8")
        for name, path in sorted(files.items()):
            with self.subTest(role=name), path.open("rb") as source:
                role = tomllib.load(source)
                self.assertEqual(set(role), ROLE_FIELDS)
                self.assertEqual(role["name"], name)
                for field in ("description", "developer_instructions"):
                    self.assertIsInstance(role[field], str)
                    self.assertTrue(role[field].strip(), f"{name} has an empty {field}")
                check_route(name, role["developer_instructions"], guide)

    def test_project_enables_agent_message_notifications(self):
        with (ROOT / ".codex/config.toml").open("rb") as source:
            config = tomllib.load(source)
        self.assertIs(config["features"]["wake_on_agent_messages"], True)

    def test_rejects_route_to_the_wrong_role(self):
        with self.assertRaisesRegex(ValueError, "must reference"):
            check_route("developer", "Read docs/native.md#reviewer.", "## Developer\n## Reviewer\n")

    def test_rejects_route_to_heading_only_present_in_an_example(self):
        with self.assertRaisesRegex(ValueError, "missing the heading"):
            check_route("developer", "Read docs/native.md#developer.", "```markdown\n## Developer\n```\n")


if __name__ == "__main__":
    unittest.main()
