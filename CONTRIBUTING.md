# 贡献与课程迭代指南（Contributing）

欢迎一起把这套开源 AI 伴学课程持续迭代得更好！你可以新增关卡、更新过时的官方课程链接、补充更接地气的职场案例，或优化 `SKILL.md` 的教学体验。

## 仓库边界铁律

1. **`skills/learn-ai-with-agent/` 内严禁放入任何可执行脚本**（`.py` / `.sh` / `.js` / `.bat` / `.ps1` 等）。这样无论是通过 GitHub 直装还是 Release `.zip` 导入 WorkBuddy / 豆包 / 千问，都能 100% 离线安全通过审查。
2. **禁止使用推广短链或第三方跳转链**（如 `imp.i384100.net`、`t.co/`）。所有延伸阅读必须使用官方直链。
3. **坚持原创中文提炼**：不搬运受版权保护的视频字幕或全文翻译，只写精炼易懂的中文核心讲义 + 可执行的沙盒演练题 + 客观评分标准。

## 如何新增一关（无需改动 `SKILL.md`）

1. 复制 `skills/learn-ai-with-agent/templates/level-template.md` 到对应梯队目录（例如 `skills/learn-ai-with-agent/curriculum/tier3-agents/T3-06-xxx.md`）。
2. 保留全部 **7 个必填章节**，并在第 4 节写清可客观检查的 `通关标准`（Rubric）和两级卡壳提示。
3. 在 `skills/learn-ai-with-agent/curriculum/index.yaml` 中注册该关卡条目（指定稳定 `id`、所属 `tier`、`tracks`、`prerequisites` 与相对路径 `file`）。
4. 如新增了官方参考源，在 `skills/learn-ai-with-agent/curriculum/sources.md` 登记，并在 `README.md` 课程总表同步更新链接。
5. 运行本地校验确保全部通过：

```bash
python tools/validate_curriculum.py
python -m unittest discover -s tests -v
```

## 如何发布新版本

1. 更新 `skills/learn-ai-with-agent/curriculum/index.yaml` 中的 `curriculum_version` 与 `CHANGELOG.md`。
2. 提交变更并打语义化版本 Tag（例如 `git tag v1.1.0 && git push origin v1.1.0`）。
3. GitHub Actions（`.github/workflows/release-skill-zip.yml`）会自动校验课程并把干净的 `learn-ai-with-agent-v1.1.0.zip` 发布到 GitHub Releases。
