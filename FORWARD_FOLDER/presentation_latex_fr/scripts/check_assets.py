from __future__ import annotations

import argparse
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MAIN = ROOT / "main.tex"
TEX_FILES = [p for p in ROOT.rglob("*.tex") if p.name != "main.tex"]
PATTERN = re.compile(r"\\safeincludegraphics(?:\[[^\]]*\])?\{([^}]+)\}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--fem-root",
        type=Path,
        default=ROOT.parent,
        help="Directory that contains the FEM package folders referenced by the deck.",
    )
    return parser.parse_args()


def check_file(tex_path: Path, fem_root: Path) -> list[tuple[Path, str]]:
    missing: list[tuple[Path, str]] = []
    text = tex_path.read_text(encoding="utf-8")
    for rel in PATTERN.findall(text):
        candidate = (fem_root / rel).resolve()
        if not candidate.exists():
            missing.append((tex_path, rel))
    return missing


def main() -> int:
    args = parse_args()
    fem_root = args.fem_root.resolve()
    all_missing: list[tuple[Path, str]] = []
    for tex_file in [MAIN, *TEX_FILES]:
        all_missing.extend(check_file(tex_file, fem_root))

    if all_missing:
        print(f"Missing assets detected relative to: {fem_root}")
        for tex_path, rel in all_missing:
            print(f"  {tex_path.relative_to(ROOT)} -> {rel}")
        return 1

    print(f"All referenced presentation assets were found relative to: {fem_root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
