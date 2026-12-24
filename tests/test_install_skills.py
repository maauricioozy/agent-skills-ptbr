from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
INSTALLER = ROOT / "scripts" / "install_skills.py"


class InstallSkillsTests(unittest.TestCase):
    def run_installer(
        self, *arguments: str, home: Path | None = None
    ) -> subprocess.CompletedProcess[str]:
        environment = os.environ.copy()
        environment["PYTHONIOENCODING"] = "utf-8"
        if home is not None:
            environment["HOME"] = environment["USERPROFILE"] = str(home)
        return subprocess.run(
            [sys.executable, str(INSTALLER), *arguments],
            cwd=ROOT,
            env=environment,
            check=False,
            capture_output=True,
            text=True,
            encoding="utf-8",
        )

    def test_dry_run_does_not_create_destination(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            destination = Path(temporary) / "skills"
            result = self.run_installer(
                "--target",
                "codex",
                "--skill",
                "caprichar",
                "--destination",
                str(destination),
                "--dry-run",
            )

            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("Dry-run concluído", result.stdout)
            self.assertFalse(destination.exists())

    def test_installs_selected_skill(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            destination = Path(temporary) / "skills"
            result = self.run_installer(
                "--target",
                "claude",
                "--skill",
                "humanizar-pt",
                "--destination",
                str(destination),
            )

            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertTrue((destination / "humanizar-pt" / "SKILL.md").is_file())

    def test_default_destination_of_each_agent(self) -> None:
        for target, folder in (("codex", ".agents"), ("claude", ".claude")):
            with self.subTest(target=target), tempfile.TemporaryDirectory() as temporary:
                home = Path(temporary)
                result = self.run_installer("--target", target, "--all", home=home)

                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertTrue(
                    (home / folder / "skills" / "caprichar" / "SKILL.md").is_file()
                )
                self.assertEqual([path.name for path in home.iterdir()], [folder])

    def test_refuses_to_duplicate_skill_from_old_codex_folder(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            home = Path(temporary)
            old = home / ".codex" / "skills" / "caprichar"
            old.mkdir(parents=True)

            result = self.run_installer(
                "--target", "codex", "--skill", "caprichar", home=home
            )
            self.assertEqual(result.returncode, 2)
            self.assertIn(str(old), result.stderr)
            self.assertFalse((home / ".agents").exists())

            result = self.run_installer(
                "--target", "codex", "--skill", "humanizar-pt", home=home
            )
            self.assertEqual(result.returncode, 0, result.stderr)

    def test_refuses_to_overwrite_existing_skill(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            destination = Path(temporary) / "skills"
            existing = destination / "caprichar"
            existing.mkdir(parents=True)
            marker = existing / "preservar.txt"
            marker.write_text("original", encoding="utf-8")

            result = self.run_installer(
                "--target",
                "codex",
                "--skill",
                "caprichar",
                "--destination",
                str(destination),
            )

            self.assertEqual(result.returncode, 2)
            self.assertIn("instalação existente preservada", result.stderr)
            self.assertEqual(marker.read_text(encoding="utf-8"), "original")

    def test_installs_all_available_skills(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            destination = Path(temporary) / "skills"
            result = self.run_installer(
                "--target",
                "codex",
                "--all",
                "--destination",
                str(destination),
            )

            self.assertEqual(result.returncode, 0, result.stderr)
            installed = sorted(
                path.name for path in destination.iterdir() if path.is_dir()
            )
            self.assertEqual(
                installed,
                ["caprichar", "deep-research", "humanizar-pt"],
            )


if __name__ == "__main__":
    unittest.main()
