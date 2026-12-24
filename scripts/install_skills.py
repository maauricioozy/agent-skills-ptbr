#!/usr/bin/env python3
"""Install public skills without overwriting an existing installation."""

from __future__ import annotations

import argparse
import shutil
import sys
import uuid
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"
DEFAULT_TARGETS = {
    # https://learn.chatgpt.com/docs/build-skills
    "codex": Path.home() / ".agents" / "skills",
    # https://code.claude.com/docs/en/skills
    "claude": Path.home() / ".claude" / "skills",
}
# Até a 0.2.0, este instalador usava esta pasta. O Codex ainda a lê, e uma cópia em
# cada lugar faria a mesma skill aparecer duas vezes.
OLD_TARGETS = {"codex": Path.home() / ".codex" / "skills"}


def available_skills() -> list[str]:
    """Return installable skill directories in deterministic order."""
    return sorted(
        path.name
        for path in SKILLS_DIR.iterdir()
        if path.is_dir() and (path / "SKILL.md").is_file()
    )


def select_skills(requested: list[str], install_all: bool) -> list[str]:
    """Validate the requested names and return the installation set."""
    available = available_skills()
    if install_all:
        return available

    unknown = sorted(set(requested) - set(available))
    if unknown:
        choices = ", ".join(available)
        raise ValueError(
            f"skill desconhecida: {', '.join(unknown)}. Disponíveis: {choices}"
        )
    return list(dict.fromkeys(requested))


def install_skill(source: Path, destination: Path) -> None:
    """Copy one skill through a disposable staging directory."""
    staging = destination.parent / (
        f".{destination.name}.installing-{uuid.uuid4().hex}"
    )
    try:
        shutil.copytree(source, staging)
        if destination.exists() or destination.is_symlink():
            raise FileExistsError(destination)
        staging.rename(destination)
    finally:
        if staging.exists():
            shutil.rmtree(staging)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "Instala skills no Codex ou Claude Code sem alterar instalações existentes."
        )
    )
    parser.add_argument(
        "--target",
        choices=sorted(DEFAULT_TARGETS),
        required=True,
        help="Agente que receberá as skills.",
    )
    selection = parser.add_mutually_exclusive_group(required=True)
    selection.add_argument(
        "--skill",
        action="append",
        default=[],
        help="Nome de uma skill. Repita a opção para instalar mais de uma.",
    )
    selection.add_argument(
        "--all",
        action="store_true",
        help="Seleciona todas as skills do pacote.",
    )
    parser.add_argument(
        "--destination",
        type=Path,
        help="Raiz alternativa para instalação e testes.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Mostra o plano sem criar pastas ou copiar arquivos.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        selected = select_skills(args.skill, args.all)
    except ValueError as exc:
        print(f"ERRO: {exc}", file=sys.stderr)
        return 2

    target_root = (
        args.destination.expanduser()
        if args.destination is not None
        else DEFAULT_TARGETS[args.target]
    )
    destinations = {name: target_root / name for name in selected}
    occupied = list(destinations.values())
    if args.destination is None and args.target in OLD_TARGETS:
        occupied += [OLD_TARGETS[args.target] / name for name in selected]
    conflicts = [path for path in occupied if path.exists() or path.is_symlink()]
    if conflicts:
        print("ERRO: instalação existente preservada:", file=sys.stderr)
        for path in conflicts:
            print(f"  - {path}", file=sys.stderr)
        print("Para atualizar, apague as pastas desta lista e rode de novo.", file=sys.stderr)
        return 2

    action = "PLANO" if args.dry_run else "INSTALAR"
    for name, destination in destinations.items():
        print(f"{action} {name} -> {destination}")

    if args.dry_run:
        print("Dry-run concluído: nenhum arquivo foi alterado.")
        return 0

    target_root.mkdir(parents=True, exist_ok=True)
    for name, destination in destinations.items():
        install_skill(SKILLS_DIR / name, destination)

    print(f"Instalação concluída: {len(selected)} skill(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
