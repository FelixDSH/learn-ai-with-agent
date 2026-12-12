# 官方学习资源清洗总表（24 项源清单 + Skill 开放标准 → 17 关映射 + 归档提醒 + 国内平替）

本课程体系灵感来源于 `@AYi_AInotes` 整理的 4 梯队 24 项免费 AI 学习清单，并结合 `v1.1.0` 新增的个人 Skill 封装关（`T2-05`）增补 Agent Skills 开放标准与 SkillHub 官方教程源。为方便普通人无障碍学习，我们对全部资源做了四件事：

1. **去重合并**：将重复讲授基础 Prompt 或基础概念的资源融合进 17 个循序渐进的中文闯关微课；
2. **剔除推广短链**：原清单第 15–24 项包含第三方联盟追踪短链，本表已全部替换为 **Anthropic 官方免费学院（[Claude Academy](https://academy.claude.com)）** 直链并附各门课的准确检索关键词（另附 [Anthropic on Coursera](https://www.coursera.org/partners/anthropic) 官方合作主页供查阅）；
3. **标明已归档旧仓与官方继任源**：原清单中 `microsoft/autogen`（已于 2026-11-12 归档，继任架构为 `microsoft/agent-framework`）与 `anthropics/courses`（已于 2026-08-28 归档，新课已迁至 `academy.claude.com`）已显式注明；
4. **坚持原创与合规**：所有关卡正文均为原创中文提炼与沙盒实操题，不搬运受版权保护的视频字幕或全文。

## 24 项完整对照表

| 原序号 | 原始清单名称 | 清洗后官方直链 / 检索关键词 | 维护状态 | 映射关卡 |
|---:|---|---|---|---|
| 1 | Anthropic - 提示工程互动教程 | https://github.com/anthropics/prompt-eng-interactive-tutorial | 活跃 | `T1-01` ~ `T1-04` |
| 2 | Anthropic 官方课程仓库 | https://github.com/anthropics/courses → 新课已迁至 https://academy.claude.com | **已归档只读（2026-08）** | `T2-04`, `T3-03` |
| 3 | Anthropic / Claude Cookbooks | https://github.com/anthropics/claude-cookbooks（已由旧名更名） | 活跃 | `T1-02`, `T1-04`, `T2-04` |
| 4 | 微软 - 生成式 AI 入门（21 节） | https://github.com/microsoft/generative-ai-for-beginners （含 `translations/zh-CN` 官中） | 活跃 | `T2-01`, `T2-02` |
| 5 | 微软 - AI 智能体入门（18 节） | https://github.com/microsoft/ai-agents-for-beginners （含 `translations/zh-CN` 官中） | 活跃 | `T3-01` |
| 6 | Hugging Face - 智能体课程（免费带认证） | https://github.com/huggingface/agents-course <br> https://huggingface.co/learn/agents-course/zh-CN/unit0/introduction | 活跃（含官方中文） | `T3-01`, `T3-05` |
| 7 | Google Cloud - 生成式 AI 实操 Notebook | https://github.com/GoogleCloudPlatform/generative-ai | 活跃 | `T2-02`, `T2-04` |
| 8 | OpenAI Cookbook | https://github.com/openai/openai-cookbook | 活跃 | `T1-02`, `T1-04`, `T2-04` |
| 9 | DAIR.AI - 提示工程指南 | https://github.com/dair-ai/Prompt-Engineering-Guide （中文站 https://www.promptingguide.ai/zh ） | 活跃 | `T1-01`, `T1-03` |
| 10 | Andrej Karpathy - 神经网络从零到精通 | https://github.com/karpathy/nn-zero-to-hero | 经典稳定 | `T4-01` ~ `T4-03` |
| 11 | CrewAI（多智能体团队编排） | https://github.com/crewAIInc/crewAI | 活跃（开发框架） | `T3-04` |
| 12 | 微软 - AutoGen（多智能体协作框架） | https://github.com/microsoft/autogen → 继任源 https://github.com/microsoft/agent-framework | **已归档只读（2026-11）** | `T3-04` |
| 13 | Awesome LLM Apps（数百实操项目） | https://github.com/Shubhamsaboo/awesome-llm-apps （原生支持 DeepSeek/Qwen） | 活跃 | `T3-05` |
| 14 | DeepLearning.AI - 免费 1 小时短课程 | https://www.deeplearning.ai/short-courses/ | 活跃 | `T2-03` |
| 15 | Anthropic：Claude 的 AI 基础 | https://academy.claude.com （站内搜索：`AI Fluency: Framework & Foundations`） | 活跃免费 | `T2-01` |
| 16 | Anthropic：用 Claude 做 AI 自动化 | https://academy.claude.com （站内搜索：`Building with the Claude API` / Workflow） | 活跃免费 | `T2-03` |
| 17 | Anthropic：用 Claude 做 AI 协作 | https://academy.claude.com （站内搜索：`Building Effective Human-Agent Teams`） | 活跃免费 | `T2-03` |
| 18 | Anthropic：用 Claude API 开发 | https://academy.claude.com （站内搜索：`Building with the Claude API`） | 活跃免费 | `T2-04` |
| 19 | Anthropic：模型上下文协议（MCP）进阶 | https://academy.claude.com （站内搜索：`Model Context Protocol: Advanced Topics`） | 活跃免费 | `T3-02` |
| 20 | Anthropic：AI 流畅度（AI Fluency） | https://academy.claude.com （站内搜索：`AI Fluency`） | 活跃免费 | `T2-01` |
| 21 | Anthropic：人人都能用的真实世界 AI | https://academy.claude.com （站内搜索：`Claude 101` / Real-World AI） | 活跃免费 | `T2-03` |
| 22 | Anthropic：面向营销的 Claude AI | https://academy.claude.com （站内搜索：`Claude 101` / Marketing Fluency） | 活跃免费 | `T2-03` |
| 23 | Anthropic：从零开始学 Claude（Claude 101） | https://academy.claude.com （站内搜索：`Claude 101`） | 活跃免费 | `T2-01` |
| 24 | Anthropic：Claude Code 软件工程实战 | https://academy.claude.com （站内搜索：`Claude Code in Action`） | 活跃免费 | `T3-03` |

---

## `T2-05` 个人 Skill 封装补充官方源（v1.1.0 新增）

| 补充编号 | 官方源名称 | 清洗后官方直链 | 维护状态 | 映射关卡 |
|---:|---|---|---|---|
| S1 | Agent Skills 开放标准官网 | https://agentskills.io | 活跃标准 | `T2-05` |
| S2 | 腾讯 SkillHub 官方教程页 | https://skillhub.cn/tutorials | 活跃中文 | `T2-05` |

---

## 国内零阻碍平替工具对照（适合无海外账号/无信用卡学习者）

| 课程阶段 | 海外常见工具 | 国内直接可用的平替 |
|---|---|---|
| **梯队 1–2 提示词与日常办公** | Claude / ChatGPT 网页端 | 豆包、DeepSeek、通义千问、Kimi、腾讯 WorkBuddy |
| **梯队 2 API 配方与小工具（`T2-04`）** | Anthropic / OpenAI API | DeepSeek 开放平台（`deepseek-flash`）、阿里云百炼（通义千问）、字节火山方舟（豆包）、本机 Ollama 免费离线模型 |
| **梯队 2–3 无代码工作流与多 Agent** | Zapier / CrewAI / Agent Framework | 扣子（Coze 国内版）、飞书多维表格 AI / 飞书捷径、Dify（开源自部署） |
| **梯队 3 MCP 与软件工程（`T3-02` / `T3-03`）** | Claude Desktop / Claude Code | 腾讯 WorkBuddy（支持本地 `mcp.json`）、Qwen Code、Trae / Cursor |
| **梯队 4 Python 与 PyTorch 实验** | Google Colab | 魔搭社区 ModelScope（免费算力 Notebook）或本机 Python |

> **备选官方平台**：如需在 Coursera 上课并获取平台记录，可直接访问 Anthropic 官方合作主页 https://www.coursera.org/partners/anthropic 。
