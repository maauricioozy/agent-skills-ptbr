from __future__ import annotations

import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from validate_skills import PRIVATE_PATTERNS  # noqa: E402

PUBLIC_ACCOUNT = "maauricioozy"
LOCAL_PROFILE = PUBLIC_ACCOUNT[:5]


def findings(text: str) -> list[str]:
    return [label for label, pattern in PRIVATE_PATTERNS.items() if pattern.search(text)]


class PrivateReferenceTests(unittest.TestCase):
    def test_public_account_is_allowed(self) -> None:
        self.assertEqual(findings(f"https://github.com/{PUBLIC_ACCOUNT}/agent-skills-ptbr"), [])
        self.assertEqual(findings(f"https://raw.githubusercontent.com/{PUBLIC_ACCOUNT}/voz-local/main/docs/capa.png"), [])

    def test_local_profile_is_refused(self) -> None:
        for text in (f"/home/{LOCAL_PROFILE}/notas", LOCAL_PROFILE.upper(), PUBLIC_ACCOUNT[:-3], PUBLIC_ACCOUNT + "2"):
            with self.subTest(text=text):
                self.assertIn("perfil local do autor", findings(text))

    def test_package_is_valid(self) -> None:
        result = subprocess.run(
            [sys.executable, "-X", "utf8", str(ROOT / "scripts" / "validate_skills.py")],
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
