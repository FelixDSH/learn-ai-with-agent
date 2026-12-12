"""Zero-dependency validator for the learn-ai-with-agent open-source Skill repo.

Run from repository root:
    python tools/validate_curriculum.py
"""

from __future__ import annotations

import re
import sys
from pathlib import Path
from typing import Any

SKILL_NAME = "learn-ai-with-agent"
FORBIDDEN_SCRIPT_EXTS = {
    ".py",
    ".sh",
    ".bash",
    ".zsh",
    ".bat",
    ".cmd",
    ".ps1",
    ".js",
    ".mjs",
    ".cjs",
    ".ts",
    ".exe",
}
FORBIDDEN_WEB_EXTS = {".html", ".htm"}
FORBIDDEN_SKILL_EXTS = FORBIDDEN_SCRIPT_EXTS | FORBIDDEN_WEB_EXTS
ALLOWED_SKILL_EXTS = {".md", ".yaml", ".yml"}
FORBIDDEN_URL_SUBSTRINGS = (
    "imp.i384100.net",
    "https://t.co/",
    "http://t.co/",
)
REQUIRED_LEVEL_SECTIONS = (
    "关卡名片",
    "本关目标",
    "3 分钟核心讲义",
    "聊天框沙盒闯关",
    "真实工作迁移任务",
    "进阶动手实验室",
    "官方延伸阅读",
)
REQUIRED_SUPPORT_FILES = (
    "curriculum/index.yaml",
    "curriculum/sources.md",
    "curriculum/placement-test.md",
    "templates/progress-template.md",
    "templates/level-template.md",
    "templates/chat-quick-start.md",
    "templates/personal-skill-starter.md",
    "templates/visual-card-spec.md",
)
REQUIRED_SKILL_MARKERS = (
    ("~/Documents/ai-learning-workspace/", "global progress workspace path"),
    ("安装目录", "base-dir relative path clarification"),
    ("conversation_search", "ban on blind conversation_search"),
    ("新开空白对话", "new-chat anti-degradation reminder"),
    ("成品", "ban on submitting finished output copy as a prompt"),
)
REQUIRED_V11_SKILL_MARKERS = (
    ("scenarios/", "on-demand scenario packs"),
    ("visual-card-spec.md", "on-demand visual card spec"),
    ("my-skills/", "personal skills output directory"),
    ("visuals/", "interactive visual cards output directory"),
)
REQUIRED_SCENARIO_SECTIONS = (
    "适用画像",
    "讲义替换类比库",
    "高频关卡沙盒替换题",
    "个人 Skill 灵感",
)
CORE_DIAGRAM_LEVELS = (
    "T1-01",
    "T1-02",
    "T1-03",
    "T1-04",
    "T2-01",
    "T2-02",
    "T2-03",
    "T2-04",
    "T2-05",
    "T3-01",
    "T3-02",
)
FLAGSHIP_VISUAL_LEVELS = (
    "T1-01",
    "T1-02",
    "T2-02",
    "T2-05",
    "T3-01",
    "T3-02",
    "T4-03",
)
MARKDOWN_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
BARE_RELATIVE_WORKSPACE_RE = re.compile(r"(?<![/\\~])ai-learning-workspace/")
DOT_RELATIVE_WORKSPACE_RE = re.compile(r"\./ai-learning-workspace/")
SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?(?:\+[0-9A-Za-z.-]+)?$")


def _strip_inline_comment(raw: str) -> str:
    """Strip unquoted inline # comments safely."""
    in_quote: str | None = None
    for idx, ch in enumerate(raw):
        if ch in ("'", '"'):
            if in_quote is None:
                in_quote = ch
            elif in_quote == ch:
                in_quote = None
        elif ch == "#" and in_quote is None and (idx == 0 or raw[idx - 1].isspace()):
            return raw[:idx].rstrip()
    return raw.rstrip()


def _strip_quotes(raw: str) -> str:
    raw = raw.strip()
    if len(raw) >= 2 and raw[0] == raw[-1] and raw[0] in ("'", '"'):
        return raw[1:-1]
    return raw


def _parse_scalar_or_inline_list(raw: str) -> Any:
    val = _strip_inline_comment(raw).strip()
    if val.startswith("[") and val.endswith("]"):
        inner = val[1:-1].strip()
        if not inner:
            return []
        return [_strip_quotes(part) for part in inner.split(",") if part.strip()]
    if val.isdigit():
        return int(val)
    return _strip_quotes(val)


def parse_index_yaml(text: str) -> dict[str, Any]:
    """Minimal deterministic parser for curriculum/index.yaml (stdlib-only)."""
    data: dict[str, Any] = {"tracks": [], "levels": [], "scenarios": []}
    current_section: str | None = None
    current_item: dict[str, Any] | None = None

    for raw_line in text.splitlines():
        line = _strip_inline_comment(raw_line)
        stripped = line.strip()
        if not stripped:
            continue

        indent = len(line) - len(line.lstrip(" "))
        if indent == 0:
            current_item = None
            if ":" not in stripped:
                continue
            key, rest = stripped.split(":", 1)
            key = key.strip()
            rest = rest.strip()
            if rest:
                data[key] = _parse_scalar_or_inline_list(rest)
                current_section = None
            else:
                data.setdefault(key, [])
                current_section = key
            continue

        if current_section in ("tracks", "levels", "scenarios"):
            if stripped.startswith("- "):
                current_item = {}
                data[current_section].append(current_item)
                body = stripped[2:].strip()
                if ":" in body:
                    k, v = body.split(":", 1)
                    current_item[k.strip()] = _parse_scalar_or_inline_list(v)
            elif current_item is not None and ":" in stripped:
                k, v = stripped.split(":", 1)
                current_item[k.strip()] = _parse_scalar_or_inline_list(v)

    return data


def _parse_frontmatter(text: str) -> tuple[dict[str, str] | None, str]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, text
    end_idx = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end_idx = i
            break
    if end_idx is None:
        return None, text

    fm: dict[str, str] = {}
    current_key: str | None = None
    for line in lines[1:end_idx]:
        if not line.strip() or line.strip().startswith("#"):
            continue
        if not line.startswith(" ") and ":" in line:
            k, v = line.split(":", 1)
            key = k.strip()
            val = v.strip()
            if val in ("|", ">", "|-", ">-"):
                fm[key] = ""
                current_key = key
            else:
                fm[key] = _strip_quotes(val)
                current_key = None
        elif current_key is not None:
            fm[current_key] = (fm[current_key] + "\n" + line.strip()).strip()

    body = "\n".join(lines[end_idx + 1 :])
    return fm, body


def _check_relative_links(
    md_path: Path,
    repo_root: Path,
    errors: list[str],
    must_stay_within: Path | None = None,
) -> None:
    text = md_path.read_text(encoding="utf-8")
    for match in MARKDOWN_LINK_RE.finditer(text):
        target = match.group(1).strip()
        if (
            not target
            or target.startswith("#")
            or target.startswith("http://")
            or target.startswith("https://")
            or target.startswith("mailto:")
        ):
            continue
        clean_target = target.split("#", 1)[0]
        if not clean_target:
            continue
        resolved = (md_path.parent / clean_target).resolve()
        rel = md_path.relative_to(repo_root)
        if not resolved.exists():
            errors.append(f"{rel}: broken relative link -> {target}")
        elif must_stay_within is not None:
            try:
                resolved.relative_to(must_stay_within.resolve())
            except ValueError:
                errors.append(f"{rel}: skill-internal link escapes skill directory -> {target}")


def _validate_core_lecture_diagram(text: str) -> str | None:
    """Ensure '## 3. 3 分钟核心讲义' contains at least one non-empty fenced diagram."""
    in_section_3 = False
    found_section_3 = False
    in_fence = False
    fence_len = 0
    current_block_lines: list[str] = []
    has_nonempty_fenced_block = False

    for line in text.splitlines():
        stripped = line.strip()

        if not in_section_3:
            if not in_fence and re.match(r"^\s{0,3}##\s*3\.", line):
                in_section_3 = True
                found_section_3 = True
                continue
            if not in_fence:
                m = re.match(r"^(`{3,})", stripped)
                if m:
                    in_fence = True
                    fence_len = len(m.group(1))
            else:
                if stripped.startswith("`" * fence_len) and stripped.strip("`").strip() == "":
                    in_fence = False
                    fence_len = 0
            continue

        if not in_fence and re.match(r"^\s{0,3}##\s*4\.", line):
            break

        if not in_fence:
            m = re.match(r"^(`{3,})", stripped)
            if m:
                in_fence = True
                fence_len = len(m.group(1))
                current_block_lines = []
        else:
            if stripped.startswith("`" * fence_len) and stripped.strip("`").strip() == "":
                if any(block_line.strip() for block_line in current_block_lines):
                    has_nonempty_fenced_block = True
                in_fence = False
                fence_len = 0
                current_block_lines = []
            else:
                current_block_lines.append(line)

    if not found_section_3:
        return "missing '## 3. 3 分钟核心讲义' section"
    if in_fence:
        return "has unclosed fenced code block (```) in '## 3. 3 分钟核心讲义'"
    if not has_nonempty_fenced_block:
        return "must include a non-empty fenced code block diagram (```...```) in '## 3. 3 分钟核心讲义'"
    return None


def _check_workspace_paths(
    path: Path,
    content: str,
    skill_dir: Path,
    repo_root: Path,
    errors: list[str],
) -> None:
    rel_repo = path.relative_to(repo_root)
    rel_skill = path.relative_to(skill_dir).as_posix()
    allow_dot_warning = rel_skill in ("SKILL.md", "templates/progress-template.md")

    for line_no, line in enumerate(content.splitlines(), start=1):
        if BARE_RELATIVE_WORKSPACE_RE.search(line):
            errors.append(
                f"{rel_repo}:{line_no}: bare relative 'ai-learning-workspace/' is forbidden; "
                "use global '~/Documents/ai-learning-workspace/' instead"
            )
        if DOT_RELATIVE_WORKSPACE_RE.search(line):
            if allow_dot_warning and ("禁止" in line or "严禁" in line):
                continue
            errors.append(
                f"{rel_repo}:{line_no}: forbidden relative './ai-learning-workspace/' path; "
                "use global '~/Documents/ai-learning-workspace/' instead"
            )


def validate_repo(repo_root: Path) -> list[str]:
    errors: list[str] = []
    skill_dir = repo_root / "skills" / SKILL_NAME

    if not skill_dir.is_dir():
        return [f"Missing skill directory: {skill_dir}"]

    # 1. Zero executable scripts, zero HTML files, and allowlist-only extensions inside skill directory
    for path in sorted(skill_dir.rglob("*")):
        if not path.is_file():
            continue
        ext = path.suffix.lower()
        rel = path.relative_to(repo_root)
        if ext in FORBIDDEN_SCRIPT_EXTS:
            errors.append(f"Executable script not allowed inside skill directory: {rel}")
        elif ext in FORBIDDEN_WEB_EXTS:
            errors.append(f"HTML file not allowed inside skill directory: {rel}")
        elif ext not in ALLOWED_SKILL_EXTS:
            errors.append(
                f"Unsupported file extension inside skill directory (only .md/.yaml/.yml allowed): {rel}"
            )

    # 2. Validate SKILL.md frontmatter, line budget, and v1.0.1 / v1.1.0 runtime invariants
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        errors.append("Missing skills/learn-ai-with-agent/SKILL.md")
    else:
        skill_text = skill_md.read_text(encoding="utf-8")
        line_count = len(skill_text.splitlines())
        if line_count > 300:
            errors.append(f"SKILL.md exceeds 300 lines limit ({line_count} lines)")
        fm, _ = _parse_frontmatter(skill_text)
        if fm is None:
            errors.append("SKILL.md is missing valid YAML frontmatter")
        else:
            if fm.get("name") != SKILL_NAME:
                errors.append(
                    f"SKILL.md frontmatter name must be '{SKILL_NAME}', got '{fm.get('name')}'"
                )
            desc = fm.get("description", "")
            if not desc:
                errors.append("SKILL.md frontmatter description is required")
            elif len(desc) > 1024:
                errors.append(
                    f"SKILL.md frontmatter description exceeds 1024 chars ({len(desc)} chars)"
                )
            slug = fm.get("slug", "")
            if not slug or not (2 <= len(slug) <= 128) or not SLUG_RE.match(slug):
                errors.append(
                    f"SKILL.md frontmatter slug must be valid kebab-case (2-128 chars), got '{slug}'"
                )
            if not fm.get("displayName", "").strip():
                errors.append("SKILL.md frontmatter displayName is required for SkillHub")
            ver = fm.get("version", "")
            if not ver or not SEMVER_RE.match(ver):
                errors.append(f"SKILL.md frontmatter version must be valid SemVer, got '{ver}'")
        for marker, label in REQUIRED_SKILL_MARKERS:
            if marker not in skill_text:
                errors.append(f"SKILL.md missing required v1.0.1 invariant ({label}): '{marker}'")
        for marker, label in REQUIRED_V11_SKILL_MARKERS:
            if marker not in skill_text:
                errors.append(f"SKILL.md missing required v1.1.0 invariant ({label}): '{marker}'")

    # 3. Validate required support files exist and are non-empty
    for rel_support in REQUIRED_SUPPORT_FILES:
        support_path = skill_dir / rel_support
        if not support_path.is_file() or not support_path.read_text(encoding="utf-8").strip():
            errors.append(f"Missing or empty support file: skills/{SKILL_NAME}/{rel_support}")

    # 4. Validate curriculum/index.yaml, referenced levels, core diagrams, and scenarios
    index_path = skill_dir / "curriculum" / "index.yaml"
    if index_path.is_file():
        index_data = parse_index_yaml(index_path.read_text(encoding="utf-8"))
        if not index_data.get("curriculum_version"):
            errors.append("curriculum/index.yaml missing curriculum_version")

        tracks = index_data.get("tracks", [])
        levels = index_data.get("levels", [])
        scenarios = index_data.get("scenarios", [])
        if not tracks:
            errors.append("curriculum/index.yaml defines no tracks")
        if not levels:
            errors.append("curriculum/index.yaml defines no levels")
        if not isinstance(scenarios, list) or not scenarios:
            errors.append("curriculum/index.yaml defines no scenarios")

        track_levels_map: dict[str, set[str]] = {}
        seen_ids: set[str] = set()

        for lvl in levels:
            lid = lvl.get("id")
            if not lid:
                errors.append("curriculum/index.yaml has a level missing 'id'")
                continue
            if lid in seen_ids:
                errors.append(f"Duplicate level id in index.yaml: {lid}")
            seen_ids.add(lid)

        for track in tracks:
            tid = track.get("id", "<unknown>")
            ref_list = track.get("levels", [])
            track_levels_map[tid] = set(ref_list)
            for ref_lid in ref_list:
                if ref_lid not in seen_ids:
                    errors.append(f"Track '{tid}' references unknown level '{ref_lid}'")

        for lvl in levels:
            lid = lvl.get("id", "<unknown>")
            for prereq in lvl.get("prerequisites", []):
                if prereq not in seen_ids:
                    errors.append(f"Level '{lid}' has unknown prerequisite '{prereq}'")
            lvl_tracks = set(lvl.get("tracks", []))
            for tid in lvl_tracks:
                if tid not in track_levels_map:
                    errors.append(f"Level '{lid}' references unknown track '{tid}'")
                elif lid not in track_levels_map[tid]:
                    errors.append(
                        f"Bidirectional mismatch: level '{lid}' lists track '{tid}', "
                        f"but track '{tid}' omits '{lid}'"
                    )
            for tid, t_levels in track_levels_map.items():
                if lid in t_levels and tid not in lvl_tracks:
                    errors.append(
                        f"Bidirectional mismatch: track '{tid}' lists level '{lid}', "
                        f"but level '{lid}' omits track '{tid}'"
                    )

            rel_file = lvl.get("file")
            if not rel_file:
                errors.append(f"Level '{lid}' missing 'file' path in index.yaml")
                continue
            lvl_path = skill_dir / rel_file
            if not lvl_path.is_file():
                errors.append(f"Level '{lid}' file does not exist: {rel_file}")
                continue

            lvl_text = lvl_path.read_text(encoding="utf-8")
            for heading in REQUIRED_LEVEL_SECTIONS:
                if heading not in lvl_text:
                    errors.append(f"Level '{lid}' ({rel_file}) missing required section: {heading}")
            if "通关标准" not in lvl_text:
                errors.append(f"Level '{lid}' ({rel_file}) missing grading rubric marker: 通关标准")
            if lid in CORE_DIAGRAM_LEVELS:
                diagram_err = _validate_core_lecture_diagram(lvl_text)
                if diagram_err:
                    errors.append(f"Level '{lid}' ({rel_file}) {diagram_err}")
            if lid in FLAGSHIP_VISUAL_LEVELS and "画个互动图" not in lvl_text:
                errors.append(
                    f"Flagship level '{lid}' ({rel_file}) missing interactive visual prompt: '画个互动图'"
                )

        # Validate scenarios
        seen_scenario_ids: set[str] = set()
        scenarios_root = (skill_dir / "scenarios").resolve()
        for scn in (scenarios if isinstance(scenarios, list) else []):
            sid = scn.get("id")
            if not sid or not isinstance(sid, str):
                errors.append("curriculum/index.yaml has a scenario missing 'id'")
                continue
            if sid in seen_scenario_ids:
                errors.append(f"Duplicate scenario id in index.yaml: {sid}")
            seen_scenario_ids.add(sid)

            sname = scn.get("name")
            if not sname or not isinstance(sname, str) or not sname.strip():
                errors.append(f"Scenario '{sid}' missing 'name' in index.yaml")

            keywords = scn.get("keywords")
            if (
                not isinstance(keywords, list)
                or not keywords
                or not all(isinstance(kw, str) and kw.strip() for kw in keywords)
            ):
                errors.append(f"Scenario '{sid}' must define a non-empty 'keywords' list in index.yaml")

            rel_file = scn.get("file")
            if not rel_file or not isinstance(rel_file, str):
                errors.append(f"Scenario '{sid}' missing 'file' path in index.yaml")
                continue

            scn_path = (skill_dir / rel_file).resolve()
            try:
                scn_path.relative_to(scenarios_root)
            except ValueError:
                errors.append(f"Scenario '{sid}' file must be inside scenarios/: {rel_file}")
                continue

            if not scn_path.is_file():
                errors.append(f"Scenario '{sid}' file does not exist: {rel_file}")
                continue

            scn_text = scn_path.read_text(encoding="utf-8")
            for heading in REQUIRED_SCENARIO_SECTIONS:
                if heading not in scn_text:
                    errors.append(
                        f"Scenario '{sid}' ({rel_file}) missing required section: {heading}"
                    )

    # 5. Forbidden affiliate/shortener URL scan, workspace relative path checks, and relative link checks
    scan_paths: list[Path] = [p for p in skill_dir.rglob("*") if p.is_file()]
    readme = repo_root / "README.md"
    if readme.is_file():
        scan_paths.append(readme)
        _check_relative_links(readme, repo_root, errors)
    else:
        errors.append("Missing root README.md")

    for path in sorted(scan_paths):
        if path.suffix.lower() not in (".md", ".yaml", ".yml", ".txt"):
            continue
        content = path.read_text(encoding="utf-8")
        for bad_url in FORBIDDEN_URL_SUBSTRINGS:
            if bad_url in content:
                rel = path.relative_to(repo_root)
                errors.append(f"Forbidden URL '{bad_url}' found in {rel}")
        if path != readme:
            _check_workspace_paths(path, content, skill_dir, repo_root, errors)
            if path.suffix.lower() == ".md":
                _check_relative_links(path, repo_root, errors, must_stay_within=skill_dir)

    return errors


def main() -> int:
    repo_root = Path(__file__).resolve().parent.parent
    errors = validate_repo(repo_root)
    if errors:
        print(f"VALIDATION FAILED ({len(errors)} issue(s)):")
        for err in errors:
            print(f"  - {err}")
        return 1

    index_data = parse_index_yaml(
        (repo_root / "skills" / SKILL_NAME / "curriculum" / "index.yaml").read_text(encoding="utf-8")
    )
    print(
        f"VALIDATION PASSED: version={index_data.get('curriculum_version')}, "
        f"tracks={len(index_data.get('tracks', []))}, "
        f"levels={len(index_data.get('levels', []))}, "
        f"scenarios={len(index_data.get('scenarios', []))}, "
        "scripts_in_skill=0, html_in_skill=0"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
