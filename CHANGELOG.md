# Changelog

本项目遵循 [语义化版本（Semantic Versioning）](https://semver.org/lang/zh-CN/)。
所有关卡均使用稳定 ID（如 `T1-01`、`T3-02`），版本升级不会破坏学习者已有的本地进度或存档卡。

## [1.0.3] - 2026-12-13

### Added (SkillHub 官方商店上架规范适配)
- 按腾讯 SkillHub 官方发布规范（`skillhub.cn/ai/release.md`）在 `SKILL.md` frontmatter 补齐必填与推荐字段：`slug`、`displayName`、`version`、`summary`、`tags`、`license`、`homepage`，同时 100% 保持 `agentskills.io`（`name`/`description`）跨端兼容。
- `tools/validate_curriculum.py` 新增 SkillHub 必填字段与 SemVer / kebab-case 校验。

## [1.0.2] - 2026-12-13

### Improved (v1.0.1 零基础真机压测体验微调)
- **精准补全 WorkBuddy GUI 导入路径**：在 `README.md` 更新实机核验的精确菜单路径（`专家·技能·连接器 → 顶部「技能」→「+ 添加技能」→「上传技能」→「选择 ZIP 文件」`）及安装计数延迟提示。
- **收敛首次破冰话术**：在 `SKILL.md` 明确首次 3 问后立刻停下等待、不额外寒暄或要求互相起昵称；漏答补问时明确告知「你的核心痛点会在第 1 关第 3 拍亲手解决，先用小场景热身」，消除小白预期落差。

## [1.0.1] - 2026-12-12

### Fixed (WorkBuddy 真机 E2E 验收 + 静态深审整改)
- **修复跨会话丢档（P0-1）**：废除相对路径 `./ai-learning-workspace/` 默认落盘策略，所有本地文件模式统一固定读写唯一全局目录 `~/Documents/ai-learning-workspace/`（Windows 显式标明 `C:/Users/<用户名>/Documents/ai-learning-workspace/`，兜底 `~/.learn-ai-with-agent/`），落盘后强制报出完整绝对路径。
- **新增防降智/省积分切窗提醒（P0-2）**：`SKILL.md` 第 4 拍明确要求每关通关后提醒用户新开空白对话发「继续学AI」学下一关，避免单对话过长导致评分放水与额度浪费。
- **修复安装指引误导（P0-3）**：`README.md` 改为三路分流——桌面小白（WorkBuddy）首选离线 `.zip` 拖入（免 Git、免翻墙、走安全扫描），已装 Git/开发者走 GitHub 链接或 `npx skills add`，豆包/DeepSeek/千问纯聊天端改为 10 秒复制单段自包含启动卡。
- **升级纯聊天端续学体验（P0-4）**：`templates/chat-quick-start.md` 与 `progress-template.md` 升级为自带极简教练规矩 + 6 行状态位 + 已沉淀模板名的单段自包含续学凭证，手机端无需解压 `.zip` 逐关上传 `.md`，并补回跳级入口。
- **修复 4 处关卡 Rubric 硬伤（P0-5）**：修正 `T1-04`（硬审查 Prompt 本身拒答与引证条款）、`T2-02`（补齐少样本阶梯与无 Temperature 旋钮控温）、`T3-02`（第 2 级骨架补回 `Client` 槽位）、`T4-01`（放宽收敛区间为 `7 < y <= 10` 并校验 `Δw > Δb`）。
- **明确 Skill 内部路径基准（P0-6）**：`SKILL.md` 显式声明 `curriculum/` 与 `templates/` 均相对于 `SKILL.md` 所在安装目录。
- **补齐 P1/P2 教学体验与事实校准**：新增「第 1 拍示范不剧透第 3 拍痛点」「读档失败禁止盲调 `conversation_search`」「禁交成品文案冒充指令」「15 分钟档位收敛节奏」「老手跳级可指定起始梯队」；标注已归档旧仓（`microsoft/autogen` → `microsoft/agent-framework`、`anthropics/courses` → `academy.claude.com`）并增补国内零门槛工具平替；新增 `T3-03` 3 文件模拟仓库、校准 `T3-05` 前置与测试数、`T1-02`/`T3-01`/`T3-04`/`T4-02`/`T4-03` 细节打磨。
- **强化自动化回归测试**：`tools/validate_curriculum.py` 新增禁止默认相对路径、双向轨道/关卡一致性、`SKILL.md` 关键防退化规则与 `README.md` 无误导表述校验。

## [1.0.0] - 2026-12-12

### Added
- 发布首个完整开源版本 `learn-ai-with-agent`（人机共读单 Skill 开源课程库）。
- 完整清洗并核验原系列 24 项免费 AI 学习资源，剔除推广短链，全部替换为官方直链（`curriculum/sources.md`）。
- 完整上线 4 个梯队、共 16 个自包含中文闯关微课与 3 条自适应学习轨道。
- 上线双模式进度记忆、离线 CI 校验器与自动构建干净 Skill `.zip` 的 GitHub Release 工作流。
