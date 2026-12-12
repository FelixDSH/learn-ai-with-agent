import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

from tools.build_release_zip import build_skill_zip
from tools.validate_curriculum import parse_index_yaml, validate_repo


def _make_valid_repo(root: Path) -> None:
    skill_dir = root / "skills" / "learn-ai-with-agent"
    (skill_dir / "curriculum" / "tier1-prompt").mkdir(parents=True)
    (skill_dir / "templates").mkdir(parents=True)

    (root / "README.md").write_text(
        "# Learn AI With Agent\n\n[T1-01](skills/learn-ai-with-agent/curriculum/tier1-prompt/T1-01-demo.md)\n",
        encoding="utf-8",
    )

    (skill_dir / "SKILL.md").write_text(
        "---\n"
        "name: learn-ai-with-agent\n"
        "slug: learn-ai-with-agent\n"
        "displayName: AI 指挥官开源伴学私教\n"
        "version: 1.0.3\n"
        "description: Use when a user wants to learn AI systematically with an interactive coach.\n"
        "---\n\n"
        "# Learn AI With Agent\n\n"
        "相对于本 SKILL.md 所在的 Skill 安装目录。\n"
        "固定全局路径 ~/Documents/ai-learning-workspace/。\n"
        "严禁调用 conversation_search。\n"
        "下一关请新开空白对话继续。\n"
        "禁止直接交成品文案冒充指令。\n",
        encoding="utf-8",
    )

    (skill_dir / "curriculum" / "index.yaml").write_text(
        'curriculum_version: "1.0.1" # current version\n'
        "tracks:\n"
        "  - id: track-a\n"
        '    name: "零代码职场指挥官"\n'
        "    levels: [T1-01]\n"
        "levels:\n"
        "  - id: T1-01\n"
        "    tier: 1\n"
        '    title: "测试关卡"\n'
        '    file: "curriculum/tier1-prompt/T1-01-demo.md"\n'
        "    minutes: 15\n"
        '    code_level: "零代码"\n'
        "    tracks: [track-a]\n"
        "    prerequisites: []\n",
        encoding="utf-8",
    )

    (skill_dir / "curriculum" / "sources.md").write_text("# Sources\n", encoding="utf-8")
    (skill_dir / "curriculum" / "placement-test.md").write_text("# Placement Test\n", encoding="utf-8")
    (skill_dir / "templates" / "progress-template.md").write_text("# Progress\n", encoding="utf-8")
    (skill_dir / "templates" / "level-template.md").write_text("# Level Template\n", encoding="utf-8")
    (skill_dir / "templates" / "chat-quick-start.md").write_text("# Quick Start\n", encoding="utf-8")

    (skill_dir / "curriculum" / "tier1-prompt" / "T1-01-demo.md").write_text(
        "# T1-01｜测试关卡\n\n"
        "## 1. 关卡名片\n| 项目 | 内容 |\n|---|---|\n| 编号 | T1-01 |\n\n"
        "## 2. 本关目标\n学完就能写清指令。\n\n"
        "## 3. 3 分钟核心讲义\n清晰指令最重要。\n\n"
        "## 4. 聊天框沙盒闯关\n题目内容。\n\n### 通关标准\n- 明确角色\n\n"
        "## 5. 真实工作迁移任务\n保存到 `~/Documents/ai-learning-workspace/my-toolkit/T1-01-demo.md`。\n\n"
        "## 6. 进阶动手实验室（可选）\n去官方仓库看一看。\n\n"
        "## 7. 官方延伸阅读\n- https://github.com/anthropics/prompt-eng-interactive-tutorial\n",
        encoding="utf-8",
    )


class ValidateCurriculumTests(unittest.TestCase):
    def test_valid_minimal_repo_passes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_valid_repo(root)
            errors = validate_repo(root)
            self.assertEqual(errors, [])

    def test_rejects_executable_script_inside_skill_dir(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_valid_repo(root)
            (root / "skills" / "learn-ai-with-agent" / "helper.py").write_text("print(1)\n", encoding="utf-8")
            errors = validate_repo(root)
            self.assertTrue(any("executable script" in e.lower() for e in errors), errors)

    def test_rejects_affiliate_or_shortener_urls(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_valid_repo(root)
            level = root / "skills" / "learn-ai-with-agent" / "curriculum" / "tier1-prompt" / "T1-01-demo.md"
            level.write_text(level.read_text(encoding="utf-8") + "\nhttps://imp.i384100.net/9Vyr33\n", encoding="utf-8")
            errors = validate_repo(root)
            self.assertTrue(any("forbidden url" in e.lower() for e in errors), errors)

    def test_rejects_missing_required_level_section_or_rubric(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_valid_repo(root)
            level = root / "skills" / "learn-ai-with-agent" / "curriculum" / "tier1-prompt" / "T1-01-demo.md"
            level.write_text("# T1-01\n\n## 1. 关卡名片\n只有一半\n", encoding="utf-8")
            errors = validate_repo(root)
            self.assertTrue(any("missing required section" in e.lower() for e in errors), errors)
            self.assertTrue(any("通关标准" in e for e in errors), errors)

    def test_rejects_bare_relative_workspace_save_path_in_level(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_valid_repo(root)
            level = root / "skills" / "learn-ai-with-agent" / "curriculum" / "tier1-prompt" / "T1-01-demo.md"
            level.write_text(
                level.read_text(encoding="utf-8").replace(
                    "~/Documents/ai-learning-workspace/my-toolkit/",
                    "ai-learning-workspace/my-toolkit/",
                ),
                encoding="utf-8",
            )
            errors = validate_repo(root)
            self.assertTrue(any("bare relative" in e.lower() for e in errors), errors)

    def test_rejects_bidirectional_track_level_mismatch(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_valid_repo(root)
            idx = root / "skills" / "learn-ai-with-agent" / "curriculum" / "index.yaml"
            idx.write_text(
                idx.read_text(encoding="utf-8").replace("levels: [T1-01]", "levels: []"),
                encoding="utf-8",
            )
            errors = validate_repo(root)
            self.assertTrue(any("bidirectional mismatch" in e.lower() for e in errors), errors)

    def test_rejects_unknown_prerequisite_id(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_valid_repo(root)
            idx = root / "skills" / "learn-ai-with-agent" / "curriculum" / "index.yaml"
            idx.write_text(
                idx.read_text(encoding="utf-8").replace("prerequisites: []", "prerequisites: [T9-99]"),
                encoding="utf-8",
            )
            errors = validate_repo(root)
            self.assertTrue(any("unknown prerequisite" in e.lower() for e in errors), errors)

    def test_rejects_skill_md_over_line_or_description_budget_and_missing_invariants(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_valid_repo(root)
            skill_md = root / "skills" / "learn-ai-with-agent" / "SKILL.md"
            skill_md.write_text(
                "---\nname: learn-ai-with-agent\ndescription: " + ("x" * 1025) + "\n---\n" + ("line\n" * 305),
                encoding="utf-8",
            )
            errors = validate_repo(root)
            self.assertTrue(any("description" in e.lower() and "1024" in e for e in errors), errors)
            self.assertTrue(any("300 lines" in e.lower() for e in errors), errors)
            self.assertTrue(any("v1.0.1 invariant" in e.lower() for e in errors), errors)
            self.assertTrue(any("slug" in e.lower() for e in errors), errors)
            self.assertTrue(any("displayname" in e.lower() for e in errors), errors)
            self.assertTrue(any("version" in e.lower() for e in errors), errors)

    def test_rejects_broken_relative_markdown_link_in_readme_and_escaping_skill_link(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_valid_repo(root)
            (root / "README.md").write_text(
                "# Demo\n\n[Broken](skills/learn-ai-with-agent/curriculum/does-not-exist.md)\n",
                encoding="utf-8",
            )
            src = root / "skills" / "learn-ai-with-agent" / "curriculum" / "sources.md"
            src.write_text("# Sources\n\n[Escape](../../../README.md)\n", encoding="utf-8")
            errors = validate_repo(root)
            self.assertTrue(any("broken relative link" in e.lower() for e in errors), errors)
            self.assertTrue(any("escapes skill directory" in e.lower() for e in errors), errors)

    def test_parse_index_yaml_strips_inline_comments(self) -> None:
        parsed = parse_index_yaml(
            'curriculum_version: "1.0.1" # note\n'
            "tracks:\n"
            "  - id: track-a # comment\n"
            "    levels: [T1-01] # inline list comment\n"
            "levels:\n"
            "  - id: T1-01\n"
            "    minutes: 15 # mins\n"
            "    tracks: [track-a]\n"
        )
        self.assertEqual(parsed["curriculum_version"], "1.0.1")
        self.assertEqual(parsed["tracks"][0]["levels"], ["T1-01"])
        self.assertEqual(parsed["levels"][0]["minutes"], 15)

    def test_build_skill_zip_creates_clean_nested_archive(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_valid_repo(root)
            (root / "tools").mkdir()
            (root / "tools" / "dev_only.py").write_text("print('dev')\n", encoding="utf-8")
            zip_path = build_skill_zip(root, "v1.0.1")
            self.assertTrue(zip_path.is_file())
            with zipfile.ZipFile(zip_path, "r") as zf:
                names = zf.namelist()
                self.assertIn("learn-ai-with-agent/SKILL.md", names)
                self.assertIn("learn-ai-with-agent/curriculum/index.yaml", names)
                self.assertFalse(any(n.endswith(".py") for n in names), names)

    def test_build_release_zip_cli_script_invocation_works(self) -> None:
        repo_root = Path(__file__).resolve().parent.parent
        proc = subprocess.run(
            [sys.executable, str(repo_root / "tools" / "build_release_zip.py"), "v1.0.1"],
            cwd=str(repo_root),
            capture_output=True,
            text=True,
        )
        self.assertEqual(proc.returncode, 0, msg=proc.stderr + proc.stdout)
        self.assertIn("PACKAGED OK:", proc.stdout)


if __name__ == "__main__":
    unittest.main()
