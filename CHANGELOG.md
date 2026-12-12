# Changelog

本项目遵循 [语义化版本（Semantic Versioning）](https://semver.org/lang/zh-CN/)。
所有关卡均使用稳定 ID（如 `T1-01`、`T3-02`），版本升级不会破坏学习者已有的本地进度或存档卡。

## [1.0.0] - 2026-12-12

### Added
- 发布首个完整开源版本 `learn-ai-with-agent`（人机共读单 Skill 开源课程库）。
- 完整清洗并核验原系列 24 项免费 AI 学习资源，剔除推广短链，全部替换为官方直链（`curriculum/sources.md`）。
- 完整上线 4 个梯队、共 16 个自包含中文闯关微课（含核心讲义、聊天框沙盒演练、客观评分标准、真实工作迁移任务与进阶实验）：
  - 梯队 1（`T1-01` ~ `T1-04`）：提示词与官方配方基本功（零代码）
  - 梯队 2（`T2-01` ~ `T2-04`）：大厂系统入门与真实工作流（零代码 → 低代码）
  - 梯队 3（`T3-01` ~ `T3-05`）：多 Agent 编排、MCP 与软件工程实战
  - 梯队 4（`T4-01` ~ `T4-03`）：底层内功补齐（Karpathy 神经网络直觉导学）
- 上线 3 条自适应学习轨道（Track A / B / C）与按需加载的 4 题跳级诊断（`curriculum/placement-test.md`）。
- 上线双模式进度记忆：本地工作区档案模式 + 纯聊天端 6 行存档卡模式，以及纯聊天端单关粘贴启动指南（`templates/chat-quick-start.md`）。
- 新增离线 CI 校验器（`tools/validate_curriculum.py`）与自动构建干净 Skill `.zip` 的 GitHub Release 工作流。
