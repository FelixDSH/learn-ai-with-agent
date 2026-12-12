import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

from tools.build_release_zip import build_skill_zip
from tools.validate_curriculum import (
    CORE_DIAGRAM_LEVELS,
    FLAGSHIP_VISUAL_LEVELS,
    FORBIDDEN_SKILL_EXTS,
    REQUIRED_SCENARIO_SECTIONS,
    parse_index_yaml,
    validate_repo,
)


def _make_valid_repo(root: Path) -> None:
    skill_dir = root / "skills" / "learn-ai-with-agent"
    (skill_dir / "curriculum" / "tier1-prompt").mkdir(parents=True)
    (skill_dir / "templates").mkdir(parents=True)
    (skill_dir / "scenarios").mkdir(parents=True)

    (root / "README.md").write_text(
        "# Learn AI With Agent\n\n[T1-01](skills/learn-ai-with-agent/curriculum/tier1-prompt/T1-01-demo.md)\n",
        encoding="utf-8",
    )

    (skill_dir / "SKILL.md").write_text(
        "---\n"
        "name: learn-ai-with-agent\n"
        "slug: learn-ai-with-agent\n"
        "displayName: AI 指挥官开源伴学私教\n"
        "version: 1.1.0\n"
        "description: Use when a user wants to learn AI systematically with an interactive coach.\n"
        "---\n\n"
        "# Learn AI With Agent\n\n"
        "相对于本 SKILL.md 所在的 Skill 安装目录。\n"
        "固定全局路径 ~/Documents/ai-learning-workspace/。\n"
        "严禁调用 conversation_search。\n"
        "下一关请新开空白对话继续。\n"
        "禁止直接交成品文案冒充指令。\n"
        "按需读取 scenarios/ 场景包与 templates/visual-card-spec.md。\n"
        "个人技能目录 ~/Documents/ai-learning-workspace/my-skills/。\n"
        "可视化图解卡目录 ~/Documents/ai-learning-workspace/visuals/。\n",
        encoding="utf-8",
    )

    (skill_dir / "curriculum" / "index.yaml").write_text(
        'curriculum_version: "1.1.0" # current version\n'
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
        "    prerequisites: []\n"
        "scenarios:\n"
        "  - id: office-general\n"
        '    name: "职场通用与行政协同"\n'
        "    keywords: [行政, 助理, 职场]\n"
        '    file: "scenarios/office-general.md"\n',
        encoding="utf-8",
    )

    (skill_dir / "curriculum" / "sources.md").write_text("# Sources\n", encoding="utf-8")
    (skill_dir / "curriculum" / "placement-test.md").write_text("# Placement Test\n", encoding="utf-8")
    (skill_dir / "templates" / "progress-template.md").write_text("# Progress\n", encoding="utf-8")
    (skill_dir / "templates" / "level-template.md").write_text("# Level Template\n", encoding="utf-8")
    (skill_dir / "templates" / "chat-quick-start.md").write_text("# Quick Start\n", encoding="utf-8")
    (skill_dir / "templates" / "personal-skill-starter.md").write_text(
        "# Personal Skill Starter\n", encoding="utf-8"
    )
    (skill_dir / "templates" / "visual-card-spec.md").write_text(
        "# Visual Card Spec\n", encoding="utf-8"
    )

    (skill_dir / "scenarios" / "office-general.md").write_text(
        "# 职场通用与行政协同\n\n"
        "## 适用画像\n适合行政与综合办公人员。\n\n"
        "## 讲义替换类比库\n把提示词比作部门协同任务单。\n\n"
        "## 高频关卡沙盒替换题\nT1-01 替换情景。\n\n"
        "## 推荐封装的 3 个个人 Skill 灵感\n1. 周报归档助手\n",
        encoding="utf-8",
    )

    (skill_dir / "curriculum" / "tier1-prompt" / "T1-01-demo.md").write_text(
        "# T1-01｜测试关卡\n\n"
        "## 1. 关卡名片\n| 项目 | 内容 |\n|---|---|\n| 编号 | T1-01 |\n\n"
        "## 2. 本关目标\n学完就能写清指令。\n\n"
        "## 3. 3 分钟核心讲义\n清晰指令最重要。\n\n"
        "```text\n"
        "[角色] + [任务] + [格式] -> 稳定输出\n"
        "```\n\n"
        "💡 想更直观点着看？回复「画个互动图」即可生成本关可视化图解卡。\n\n"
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
            self.assertTrue(any("v1.1.0 invariant" in e.lower() for e in errors), errors)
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
        tmp_zip = repo_root / "dist" / "learn-ai-with-agent-v0.0.0-cli-test.zip"
        try:
            proc = subprocess.run(
                [sys.executable, str(repo_root / "tools" / "build_release_zip.py"), "v0.0.0-cli-test"],
                cwd=str(repo_root),
                capture_output=True,
                text=True,
            )
            self.assertEqual(proc.returncode, 0, msg=proc.stderr + proc.stdout)
            self.assertIn("PACKAGED OK:", proc.stdout)
            self.assertTrue(tmp_zip.is_file())
        finally:
            if tmp_zip.exists():
                tmp_zip.unlink()

    def test_rejects_html_inside_skill_dir_in_validator_and_zip_builder(self) -> None:
        for ext in (".html", ".htm"):
            with self.subTest(ext=ext):
                with tempfile.TemporaryDirectory() as tmp:
                    root = Path(tmp)
                    _make_valid_repo(root)
                    (root / "skills" / "learn-ai-with-agent" / f"card{ext}").write_text(
                        "<html><body>bad</body></html>\n", encoding="utf-8"
                    )
                    errors = validate_repo(root)
                    self.assertTrue(any("html file not allowed" in e.lower() for e in errors), errors)
                    with self.assertRaises(RuntimeError) as ctx:
                        build_skill_zip(root, "v1.1.0")
                    self.assertIn("html file not allowed", str(ctx.exception).lower())

    def test_rejects_non_allowlisted_extensions_inside_skill_dir(self) -> None:
        for ext in (".png", ".json"):
            with self.subTest(ext=ext):
                with tempfile.TemporaryDirectory() as tmp:
                    root = Path(tmp)
                    _make_valid_repo(root)
                    (root / "skills" / "learn-ai-with-agent" / f"extra{ext}").write_text(
                        "placeholder\n", encoding="utf-8"
                    )
                    errors = validate_repo(root)
                    self.assertTrue(
                        any("unsupported file extension" in e.lower() for e in errors), errors
                    )

    def test_parse_index_yaml_parses_scenarios_inline_keywords_and_comments(self) -> None:
        parsed = parse_index_yaml(
            'curriculum_version: "1.1.0" # version\n'
            "tracks:\n"
            "  - id: track-a\n"
            "    levels: [T1-01]\n"
            "levels:\n"
            "  - id: T1-01\n"
            "    tracks: [track-a]\n"
            "scenarios:\n"
            "  - id: office-general # id comment\n"
            '    name: "职场通用与行政协同" # name comment\n'
            '    keywords: [行政, 助理, "综合办公"] # inline list comment\n'
            '    file: "scenarios/office-general.md" # path comment\n'
        )
        self.assertEqual(len(parsed["scenarios"]), 1)
        scn = parsed["scenarios"][0]
        self.assertEqual(scn["id"], "office-general")
        self.assertEqual(scn["name"], "职场通用与行政协同")
        self.assertEqual(scn["keywords"], ["行政", "助理", "综合办公"])
        self.assertEqual(scn["file"], "scenarios/office-general.md")

    def test_rejects_scenario_contract_violations(self) -> None:
        with self.subTest("missing_scenarios"):
            with tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                _make_valid_repo(root)
                idx = root / "skills" / "learn-ai-with-agent" / "curriculum" / "index.yaml"
                idx.write_text(idx.read_text(encoding="utf-8").split("scenarios:")[0], encoding="utf-8")
                errors = validate_repo(root)
                self.assertTrue(any("defines no scenarios" in e.lower() for e in errors), errors)

        with self.subTest("duplicate_scenario_id"):
            with tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                _make_valid_repo(root)
                idx = root / "skills" / "learn-ai-with-agent" / "curriculum" / "index.yaml"
                idx.write_text(
                    idx.read_text(encoding="utf-8")
                    + "  - id: office-general\n"
                    + '    name: "重复场景"\n'
                    + "    keywords: [行政]\n"
                    + '    file: "scenarios/office-general.md"\n',
                    encoding="utf-8",
                )
                errors = validate_repo(root)
                self.assertTrue(any("duplicate scenario id" in e.lower() for e in errors), errors)

        with self.subTest("scenario_file_escapes_scenarios_dir"):
            with tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                _make_valid_repo(root)
                idx = root / "skills" / "learn-ai-with-agent" / "curriculum" / "index.yaml"
                idx.write_text(
                    idx.read_text(encoding="utf-8").replace(
                        'file: "scenarios/office-general.md"',
                        'file: "templates/level-template.md"',
                    ),
                    encoding="utf-8",
                )
                errors = validate_repo(root)
                self.assertTrue(any("must be inside scenarios/" in e.lower() for e in errors), errors)

        for section in REQUIRED_SCENARIO_SECTIONS:
            with self.subTest(missing_section=section):
                with tempfile.TemporaryDirectory() as tmp:
                    root = Path(tmp)
                    _make_valid_repo(root)
                    scn = root / "skills" / "learn-ai-with-agent" / "scenarios" / "office-general.md"
                    scn.write_text(
                        scn.read_text(encoding="utf-8").replace(section, "被移除章节"),
                        encoding="utf-8",
                    )
                    errors = validate_repo(root)
                    self.assertTrue(
                        any("missing required section" in e.lower() and section in e for e in errors),
                        errors,
                    )

    def test_core_lecture_diagram_validation_and_fake_heading_fences(self) -> None:
        self.assertEqual(
            CORE_DIAGRAM_LEVELS,
            ("T1-01", "T1-02", "T1-03", "T1-04", "T2-01", "T2-02", "T2-03", "T2-04", "T2-05", "T3-01", "T3-02"),
        )

        diagram_block = "```text\n[角色] + [任务] + [格式] -> 稳定输出\n```"

        for case, replacement, expected_substr in (
            ("missing_diagram", "只有纯文字讲解，没有图解代码块。", "non-empty fenced code block diagram"),
            ("empty_diagram", "```text\n   \n```", "non-empty fenced code block diagram"),
            ("unclosed_fence", "```text\n[角色] -> [任务]\n", "unclosed fenced code block"),
        ):
            with self.subTest(case=case):
                with tempfile.TemporaryDirectory() as tmp:
                    root = Path(tmp)
                    _make_valid_repo(root)
                    level = root / "skills" / "learn-ai-with-agent" / "curriculum" / "tier1-prompt" / "T1-01-demo.md"
                    level.write_text(
                        level.read_text(encoding="utf-8").replace(diagram_block, replacement),
                        encoding="utf-8",
                    )
                    errors = validate_repo(root)
                    self.assertTrue(any(expected_substr in e.lower() for e in errors), errors)

        with self.subTest("fake_h4_inside_fence_in_section3_still_passes"):
            with tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                _make_valid_repo(root)
                level = root / "skills" / "learn-ai-with-agent" / "curriculum" / "tier1-prompt" / "T1-01-demo.md"
                level.write_text(
                    level.read_text(encoding="utf-8").replace(
                        diagram_block,
                        "```markdown\n## 4. 伪标题干扰\n[A] -> [B]\n```",
                    ),
                    encoding="utf-8",
                )
                self.assertEqual(validate_repo(root), [])

        with self.subTest("fake_h3_inside_section2_fence_does_not_bypass"):
            with tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                _make_valid_repo(root)
                level = root / "skills" / "learn-ai-with-agent" / "curriculum" / "tier1-prompt" / "T1-01-demo.md"
                text = level.read_text(encoding="utf-8").replace(
                    "## 2. 本关目标\n学完就能写清指令。",
                    "## 2. 本关目标\n```markdown\n## 3. 3 分钟核心讲义\n[假图解]\n```",
                ).replace(diagram_block, "真实讲义没有围栏图解。")
                level.write_text(text, encoding="utf-8")
                errors = validate_repo(root)
                self.assertTrue(
                    any("non-empty fenced code block diagram" in e.lower() for e in errors), errors
                )

        with self.subTest("t2_05_requires_diagram_while_t3_03_does_not"):
            with tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                _make_valid_repo(root)
                t1 = root / "skills" / "learn-ai-with-agent" / "curriculum" / "tier1-prompt" / "T1-01-demo.md"
                no_diagram = t1.read_text(encoding="utf-8").replace(diagram_block, "纯文本讲义。")
                t2_05 = root / "skills" / "learn-ai-with-agent" / "curriculum" / "tier1-prompt" / "T2-05-demo.md"
                t3_03 = root / "skills" / "learn-ai-with-agent" / "curriculum" / "tier1-prompt" / "T3-03-demo.md"
                t2_05.write_text(no_diagram, encoding="utf-8")
                t3_03.write_text(no_diagram, encoding="utf-8")
                idx = root / "skills" / "learn-ai-with-agent" / "curriculum" / "index.yaml"
                idx.write_text(
                    idx.read_text(encoding="utf-8")
                    .replace("levels: [T1-01]", "levels: [T1-01, T2-05, T3-03]")
                    .replace(
                        "scenarios:",
                        "  - id: T2-05\n"
                        "    tier: 2\n"
                        '    title: "个人 Skill"\n'
                        '    file: "curriculum/tier1-prompt/T2-05-demo.md"\n'
                        "    minutes: 25\n"
                        '    code_level: "零代码"\n'
                        "    tracks: [track-a]\n"
                        "    prerequisites: [T1-01]\n"
                        "  - id: T3-03\n"
                        "    tier: 3\n"
                        '    title: "工程实战"\n'
                        '    file: "curriculum/tier1-prompt/T3-03-demo.md"\n'
                        "    minutes: 25\n"
                        '    code_level: "可选"\n'
                        "    tracks: [track-a]\n"
                        "    prerequisites: [T1-01]\n"
                        "scenarios:",
                    ),
                    encoding="utf-8",
                )
                errors = validate_repo(root)
                self.assertTrue(any("Level 'T2-05'" in e and "fenced code block diagram" in e for e in errors), errors)
                self.assertFalse(any("Level 'T3-03'" in e for e in errors), errors)

    def test_dot_relative_workspace_rules_and_warning_exemptions(self) -> None:
        forbidden_targets = (
            "curriculum/tier1-prompt/T1-01-demo.md",
            "scenarios/office-general.md",
            "templates/level-template.md",
            "templates/personal-skill-starter.md",
            "templates/visual-card-spec.md",
        )
        for rel_path in forbidden_targets:
            with self.subTest(forbidden_target=rel_path):
                with tempfile.TemporaryDirectory() as tmp:
                    root = Path(tmp)
                    _make_valid_repo(root)
                    target = root / "skills" / "learn-ai-with-agent" / rel_path
                    target.write_text(
                        target.read_text(encoding="utf-8")
                        + "\n禁止使用 ./ai-learning-workspace/progress.md\n",
                        encoding="utf-8",
                    )
                    errors = validate_repo(root)
                    self.assertTrue(
                        any("forbidden relative './ai-learning-workspace/'" in e.lower() for e in errors),
                        errors,
                    )

        for exempt_path in ("SKILL.md", "templates/progress-template.md"):
            with self.subTest(exempt_warning_line=exempt_path):
                with tempfile.TemporaryDirectory() as tmp:
                    root = Path(tmp)
                    _make_valid_repo(root)
                    target = root / "skills" / "learn-ai-with-agent" / exempt_path
                    target.write_text(
                        target.read_text(encoding="utf-8")
                        + "\n严禁使用相对路径 ./ai-learning-workspace/。\n",
                        encoding="utf-8",
                    )
                    self.assertEqual(validate_repo(root), [])

            with self.subTest(non_warning_line_rejected=exempt_path):
                with tempfile.TemporaryDirectory() as tmp:
                    root = Path(tmp)
                    _make_valid_repo(root)
                    target = root / "skills" / "learn-ai-with-agent" / exempt_path
                    target.write_text(
                        target.read_text(encoding="utf-8")
                        + "\n请把文件保存到 ./ai-learning-workspace/progress.md。\n",
                        encoding="utf-8",
                    )
                    errors = validate_repo(root)
                    self.assertTrue(
                        any("forbidden relative './ai-learning-workspace/'" in e.lower() for e in errors),
                        errors,
                    )

    def test_rejects_bare_relative_my_skills_and_visuals_paths(self) -> None:
        for rel_target, bad_path in (
            ("curriculum/tier1-prompt/T1-01-demo.md", "ai-learning-workspace/my-skills/sop/SKILL.md"),
            ("templates/visual-card-spec.md", "ai-learning-workspace/visuals/T1-01-demo.html"),
            ("scenarios/office-general.md", "ai-learning-workspace/my-skills/weekly/SKILL.md"),
        ):
            with self.subTest(bad_path=bad_path):
                with tempfile.TemporaryDirectory() as tmp:
                    root = Path(tmp)
                    _make_valid_repo(root)
                    target = root / "skills" / "learn-ai-with-agent" / rel_target
                    target.write_text(
                        target.read_text(encoding="utf-8") + f"\n写入 `{bad_path}`。\n",
                        encoding="utf-8",
                    )
                    errors = validate_repo(root)
                    self.assertTrue(any("bare relative" in e.lower() for e in errors), errors)

    def test_t2_05_bidirectional_consistency_and_real_repo_v110_zip(self) -> None:
        with self.subTest("synthetic_t2_05_track_mismatch"):
            with tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                _make_valid_repo(root)
                t1 = root / "skills" / "learn-ai-with-agent" / "curriculum" / "tier1-prompt" / "T1-01-demo.md"
                t2_05 = root / "skills" / "learn-ai-with-agent" / "curriculum" / "tier1-prompt" / "T2-05-demo.md"
                t2_05.write_text(t1.read_text(encoding="utf-8"), encoding="utf-8")
                idx = root / "skills" / "learn-ai-with-agent" / "curriculum" / "index.yaml"
                idx.write_text(
                    idx.read_text(encoding="utf-8").replace(
                        "scenarios:",
                        "  - id: T2-05\n"
                        "    tier: 2\n"
                        '    title: "个人 Skill"\n'
                        '    file: "curriculum/tier1-prompt/T2-05-demo.md"\n'
                        "    minutes: 25\n"
                        '    code_level: "零代码"\n'
                        "    tracks: [track-a]\n"
                        "    prerequisites: [T1-01]\n"
                        "scenarios:",
                    ),
                    encoding="utf-8",
                )
                errors = validate_repo(root)
                self.assertTrue(any("bidirectional mismatch" in e.lower() for e in errors), errors)

        repo_root = Path(__file__).resolve().parent.parent
        self.assertEqual(validate_repo(repo_root), [])

        index_data = parse_index_yaml(
            (repo_root / "skills" / "learn-ai-with-agent" / "curriculum" / "index.yaml").read_text(
                encoding="utf-8"
            )
        )
        self.assertEqual(index_data["curriculum_version"], "1.1.0")
        tracks_by_id = {t["id"]: t for t in index_data["tracks"]}
        levels_by_id = {l["id"]: l for l in index_data["levels"]}

        self.assertEqual(len(tracks_by_id["track-a"]["levels"]), 9)
        self.assertEqual(len(tracks_by_id["track-b"]["levels"]), 13)
        self.assertEqual(len(tracks_by_id["track-c"]["levels"]), 9)
        self.assertIn("T2-05", tracks_by_id["track-a"]["levels"])
        self.assertIn("T2-05", tracks_by_id["track-b"]["levels"])
        self.assertNotIn("T2-05", tracks_by_id["track-c"]["levels"])
        self.assertEqual(levels_by_id["T2-05"]["tracks"], ["track-a", "track-b"])
        self.assertEqual(levels_by_id["T2-05"]["prerequisites"], ["T2-03"])
        self.assertEqual(levels_by_id["T3-01"]["prerequisites"], ["T2-03"])

        for tid, track in tracks_by_id.items():
            for lid in track["levels"]:
                self.assertIn(tid, levels_by_id[lid]["tracks"])
        for lid, lvl in levels_by_id.items():
            for tid in lvl["tracks"]:
                self.assertIn(lid, tracks_by_id[tid]["levels"])

        self.assertEqual(
            [s["id"] for s in index_data["scenarios"]],
            ["office-general", "content-media", "ecommerce-ops", "sales-service", "learning-knowledge"],
        )

        proc = subprocess.run(
            [sys.executable, str(repo_root / "tools" / "build_release_zip.py"), "v1.1.0"],
            cwd=str(repo_root),
            capture_output=True,
            text=True,
        )
        self.assertEqual(proc.returncode, 0, msg=proc.stderr + proc.stdout)
        self.assertIn("PACKAGED OK:", proc.stdout)
        zip_path = repo_root / "dist" / "learn-ai-with-agent-v1.1.0.zip"
        self.assertTrue(zip_path.is_file())
        with zipfile.ZipFile(zip_path, "r") as zf:
            names = zf.namelist()
            self.assertIn("learn-ai-with-agent/SKILL.md", names)
            self.assertIn(
                "learn-ai-with-agent/curriculum/tier2-foundations/T2-05-personal-skill.md", names
            )
            self.assertIn("learn-ai-with-agent/scenarios/office-general.md", names)
            self.assertIn("learn-ai-with-agent/templates/visual-card-spec.md", names)
            self.assertFalse(
                any(Path(n).suffix.lower() in FORBIDDEN_SKILL_EXTS for n in names), names
            )

    def test_flagship_visual_prompt_required_for_flagship_levels_only(self) -> None:
        self.assertEqual(
            FLAGSHIP_VISUAL_LEVELS,
            ("T1-01", "T1-02", "T2-02", "T2-05", "T3-01", "T3-02", "T4-03"),
        )

        with self.subTest("missing_prompt_in_t1_01_fails"):
            with tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                _make_valid_repo(root)
                t1 = root / "skills" / "learn-ai-with-agent" / "curriculum" / "tier1-prompt" / "T1-01-demo.md"
                t1.write_text(
                    t1.read_text(encoding="utf-8").replace("画个互动图", "看看文字"),
                    encoding="utf-8",
                )
                errors = validate_repo(root)
                self.assertTrue(
                    any("Flagship level 'T1-01'" in e and "画个互动图" in e for e in errors),
                    errors,
                )

        with self.subTest("flagship_t2_05_fails_while_non_flagship_t3_03_passes"):
            with tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                _make_valid_repo(root)
                t1 = root / "skills" / "learn-ai-with-agent" / "curriculum" / "tier1-prompt" / "T1-01-demo.md"
                without_visual = t1.read_text(encoding="utf-8").replace("画个互动图", "看看文字")
                t2_05 = root / "skills" / "learn-ai-with-agent" / "curriculum" / "tier1-prompt" / "T2-05-demo.md"
                t3_03 = root / "skills" / "learn-ai-with-agent" / "curriculum" / "tier1-prompt" / "T3-03-demo.md"
                t2_05.write_text(without_visual, encoding="utf-8")
                t3_03.write_text(without_visual, encoding="utf-8")
                idx = root / "skills" / "learn-ai-with-agent" / "curriculum" / "index.yaml"
                idx.write_text(
                    idx.read_text(encoding="utf-8")
                    .replace("levels: [T1-01]", "levels: [T1-01, T2-05, T3-03]")
                    .replace(
                        "scenarios:",
                        "  - id: T2-05\n"
                        "    tier: 2\n"
                        '    title: "个人 Skill"\n'
                        '    file: "curriculum/tier1-prompt/T2-05-demo.md"\n'
                        "    minutes: 25\n"
                        '    code_level: "零代码"\n'
                        "    tracks: [track-a]\n"
                        "    prerequisites: [T1-01]\n"
                        "  - id: T3-03\n"
                        "    tier: 3\n"
                        '    title: "工程实战"\n'
                        '    file: "curriculum/tier1-prompt/T3-03-demo.md"\n'
                        "    minutes: 25\n"
                        '    code_level: "可选"\n'
                        "    tracks: [track-a]\n"
                        "    prerequisites: [T1-01]\n"
                        "scenarios:",
                    ),
                    encoding="utf-8",
                )
                errors = validate_repo(root)
                self.assertTrue(
                    any("Flagship level 'T2-05'" in e and "画个互动图" in e for e in errors),
                    errors,
                )
                self.assertFalse(any("T3-03" in e for e in errors), errors)


if __name__ == "__main__":
    unittest.main()
