"""Confere nos programas de verdade que as skills instaladas aparecem. Não precisa de conta nem gasta nada.

    npm install -g @openai/codex @anthropic-ai/claude-code
    python tests/check_agents.py             depois de scripts/install_skills.py
    python tests/check_agents.py --plugin    depois de instalar como plugin
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILLS = {path.parent.name for path in ROOT.glob("skills/*/SKILL.md")}


def output(*command: str) -> str:
    program = shutil.which(command[0])
    if program is None:
        sys.exit(f"{command[0]} não está instalado")
    return subprocess.run(
        [program, *command[1:]],
        stdin=subprocess.DEVNULL,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=120,
    ).stdout


def codex() -> set[str]:
    """O Codex mostra o que mandaria ao modelo, sem mandar."""
    return set(re.findall(r"- ([a-z0-9:-]+): \(file: ", output("codex", "debug", "prompt-input", "oi")))


def claude() -> set[str]:
    """O Claude Code lista as skills no primeiro evento, antes de pedir o login."""
    for line in output("claude", "-p", "oi", "--output-format", "stream-json", "--verbose").splitlines():
        event = json.loads(line)
        if event.get("subtype") == "init":
            return set(event["skills"])
    return set()


if __name__ == "__main__":
    expected = SKILLS
    if "--plugin" in sys.argv:
        plugin = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
        expected = {f"{plugin['name']}:{skill}" for skill in SKILLS}
    failed = False
    for name, listed in (("Codex", codex()), ("Claude Code", claude())):
        missing = sorted(expected - listed)
        failed = failed or bool(missing)
        print(f"{name}: " + (f"não achou {', '.join(missing)}" if missing else "achou todas"))
    sys.exit(failed)
