from __future__ import annotations

import json
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPOSITORY = "maauricioozy/agent-skills-ptbr"


def read_json(name: str) -> dict:
    return json.loads((ROOT / ".claude-plugin" / name).read_text(encoding="utf-8"))


class PluginTests(unittest.TestCase):
    def test_version_matches_changelog(self) -> None:
        changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
        latest = re.search(r"^## (\d+\.\d+\.\d+)", changelog, re.MULTILINE)
        self.assertIsNotNone(latest)
        self.assertEqual(read_json("plugin.json")["version"], latest.group(1))

    def test_readmes_teach_the_right_commands(self) -> None:
        plugin = read_json("plugin.json")["name"]
        marketplace = read_json("marketplace.json")
        self.assertEqual([entry["name"] for entry in marketplace["plugins"]], [plugin])
        for name in ("README.md", "README.en.md"):
            text = (ROOT / name).read_text(encoding="utf-8")
            for command in (
                f"claude plugin install {plugin} --marketplace {REPOSITORY}",
                f"/plugin install {plugin} --marketplace {REPOSITORY}",
                f"codex plugin marketplace add {REPOSITORY}",
                f"codex plugin add {plugin}@{marketplace['name']}",
            ):
                with self.subTest(readme=name, command=command):
                    self.assertIn(command, text)


if __name__ == "__main__":
    unittest.main()
