#!/usr/bin/env python3
"""Check the producer's native Codex role definitions and local routes."""

from pathlib import Path
import hashlib
import json
import tomllib
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / ".agents/skills/codex-relay"
ROLES = {"architect", "bigboss", "coordinator", "developer", "project_manager", "reviewer"}


class NativeRoles(unittest.TestCase):
    def test_six_project_roles_match_the_published_skill_and_receipt(self):
        files = {path.stem: path for path in (ROOT / ".codex/agents").glob("*.toml")}
        self.assertEqual(set(files), ROLES)
        receipt = json.loads((ROOT / ".codex/.codex-relay-roles.json").read_bytes())
        self.assertEqual(set(receipt["files"]), {f".codex/agents/{name}.toml" for name in ROLES})
        for name, path in sorted(files.items()):
            with self.subTest(role=name):
                content = path.read_bytes()
                self.assertEqual(content, (SKILL / "roles" / path.name).read_bytes())
                self.assertEqual(tomllib.loads(content.decode())["name"], name)
                self.assertEqual(receipt["files"][path.relative_to(ROOT).as_posix()],
                                 hashlib.sha256(content).hexdigest())

    def test_project_enables_agent_message_notifications(self):
        with (ROOT / ".codex/config.toml").open("rb") as source:
            config = tomllib.load(source)
        self.assertIs(config["features"]["wake_on_agent_messages"], True)


if __name__ == "__main__":
    unittest.main()
