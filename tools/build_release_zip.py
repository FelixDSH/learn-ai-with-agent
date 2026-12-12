"""Build a clean, zero-script Release ZIP for learn-ai-with-agent.

Works cross-platform (Windows/macOS/Linux) with Python stdlib only.
Usage:
    python tools/build_release_zip.py [version]
Example:
    python tools/build_release_zip.py v1.0.0
"""

from __future__ import annotations

import sys
import zipfile
from pathlib import Path

_REPO_ROOT = Path(__file__).resolve().parent.parent
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

from tools.validate_curriculum import FORBIDDEN_SKILL_EXTS, SKILL_NAME, parse_index_yaml, validate_repo


def build_skill_zip(repo_root: Path, version: str | None = None) -> Path:
    errors = validate_repo(repo_root)
    if errors:
        raise RuntimeError("Cannot package invalid curriculum:\n" + "\n".join(f"  - {e}" for e in errors))

    skill_dir = repo_root / "skills" / SKILL_NAME
    if not version:
        index_data = parse_index_yaml((skill_dir / "curriculum" / "index.yaml").read_text(encoding="utf-8"))
        version = f"v{index_data.get('curriculum_version', '1.0.0')}"

    dist_dir = repo_root / "dist"
    dist_dir.mkdir(parents=True, exist_ok=True)
    zip_path = dist_dir / f"{SKILL_NAME}-{version}.zip"

    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for file_path in sorted(skill_dir.rglob("*")):
            if not file_path.is_file():
                continue
            if file_path.name == ".DS_Store" or "__pycache__" in file_path.parts:
                continue
            if file_path.suffix.lower() in FORBIDDEN_SKILL_EXTS:
                raise RuntimeError(f"Refusing to package forbidden file (script/HTML): {file_path}")
            arcname = f"{SKILL_NAME}/{file_path.relative_to(skill_dir).as_posix()}"
            zf.write(file_path, arcname)

    # Verify archive structure
    with zipfile.ZipFile(zip_path, "r") as zf:
        names = zf.namelist()
        expected_entry = f"{SKILL_NAME}/SKILL.md"
        if expected_entry not in names:
            raise RuntimeError(f"ZIP verification failed: missing {expected_entry}")
        bad = [n for n in names if Path(n).suffix.lower() in FORBIDDEN_SKILL_EXTS]
        if bad:
            raise RuntimeError(f"ZIP verification failed: found forbidden script/HTML files {bad}")

    return zip_path


def main() -> int:
    repo_root = Path(__file__).resolve().parent.parent
    version = sys.argv[1] if len(sys.argv) > 1 else None
    zip_path = build_skill_zip(repo_root, version)
    with zipfile.ZipFile(zip_path, "r") as zf:
        print(f"PACKAGED OK: {zip_path} ({len(zf.namelist())} files, 0 scripts, 0 html)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
