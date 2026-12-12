# Learn AI With Agent｜给普通人的 AI 指挥官开源伴学 Skill

> **从「手搓执行」到「指挥 AI 与智能体团队」**  
> 一套**人点开 GitHub 就能读、装进 WorkBuddy / 豆包 / 千问 / Claude Code / Cursor 等任意 Agent 就能开练**的开源中文 AI 闯关课程库。

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
![Zero Scripts](https://img.shields.io/badge/Skill%20Package-Zero%20Scripts%20%7C%20Offline%20Ready-blue)
![Levels](https://img.shields.io/badge/Curriculum-4%20Tiers%20%7C%2016%20Levels-orange)

---

## 为什么做这个项目？

网上流传着一份极高质量的 4 梯队 24 项免费 AI 学习清单（涵盖 Anthropic、微软、Google Cloud、OpenAI、Hugging Face、DeepLearning.AI、CrewAI、AutoGen、Karpathy 等顶级开源资源），但普通人收藏之后几乎都会吃灰：

- **门槛混杂**：零代码提示词和 Jupyter / API / PyTorch 混在一起，不知道从哪开始；
- **环境与网络阻力**：动不动要 `git clone`、配 Python、买境外 API Key；
- **缺少实战闭环**：看懂英文教程 ≠ 会把 AI 用进明天的工作里。

如今大多数人手机或电脑上都已经装好了 **WorkBuddy、豆包、千问、Cursor、Claude Code、Qwen Code** 等软件 Agent——**既然 Agent 已经触手可及，为什么不直接让你自己的 Agent 当私教，在聊天框里 15 分钟一关带你练会？**

### 核心特性
- **100% 零脚本、离线可用**：可安装的 Skill 包（`skills/learn-ai-with-agent/`）内只有纯 Markdown 与 YAML，**没有任何可执行脚本**，拖进 WorkBuddy 轻松过安全扫描，国内无代理环境也能离线跑通全套核心关卡。
- **3 问自适应分轨**：自动识别「零代码职场人 / 工作流搭建者 / 开发者」，剪掉无关内容；进阶用户支持 4 题跳级诊断。
- **聊天框沙盒闯关**：把原本要配环境的互动课改造成「Agent 模拟执行 + 客观评分标准（Rubric）+ 两级卡壳提示」，每关强制迁移到你的真实工作任务并沉淀个人模板。
- **双模式进度记忆**：桌面/开发端自动保存本地学习档案与个人工具库；豆包/千问纯聊天端自动输出 6 行「AI学习存档卡」，跨对话、跨软件都能无缝续学。
- **清洗还原官方直链**：剔除原清单全部推广短链，全部 24 项资源还原为官方仓库与官方免费学院直链（见 [官方资源清洗总表](skills/learn-ai-with-agent/curriculum/sources.md)）。

---

## 1 分钟安装与开始学习

### 方式 1：大白话发 GitHub 链接安装（WorkBuddy / 豆包 / 千问等软件 Agent 首选）
打开你的 AI 软件（如腾讯 WorkBuddy、豆包工作任务模式、千问等），直接对它说一句：

```text
请帮我安装这个 GitHub 仓库里的 learn-ai-with-agent Skill：
https://github.com/FelixDSH/learn-ai-with-agent
```

安装完成后，在新对话里发一句：**「带我学 AI」**，回答 3 个问题即可开始闯关。

### 方式 2：一行命令安装（Claude Code / Cursor / Codex / Qwen Code / Antigravity）
```bash
# 推荐：使用标准 skills CLI 一行安装
npx skills add FelixDSH/learn-ai-with-agent

# 备选：手动复制到全局跨 Agent 技能目录
git clone https://github.com/FelixDSH/learn-ai-with-agent.git
cp -r learn-ai-with-agent/skills/learn-ai-with-agent ~/.agents/skills/
```
安装完成后，在任意对话里输入 **`带我学AI`**、**`继续学AI`** 或 **`/learn-ai`** 即可触发。

### 方式 3：离线 `.zip` 包拖入 & 纯聊天端兜底（适合无法直连或纯手机聊天 App）
- **WorkBuddy 离线拖入**：在右侧 **Releases** 下载最新的 `learn-ai-with-agent-vX.Y.Z.zip`，进入 WorkBuddy → **Skills（技能管理）** → 直接拖入上传（也可解压放到 `~/.workbuddy/skills/learn-ai-with-agent/`）。
- **豆包 / 千问手机 App 纯聊天模式（不支持导入 Skill 时）**：
  1. 打开 [纯聊天端快速启动卡](skills/learn-ai-with-agent/templates/chat-quick-start.md)，复制里面的启动提示词发给豆包/千问完成分轨；
  2. 每学一关，把下载解压后的对应**单个关卡 `.md` 文件**（如 `T1-01-clear-role.md`，仅几 KB）上传或复制粘贴到对话框即可按标准私教流程闯关。

---

## 4 梯队 16 关完整地图（也可直接在 GitHub 在线阅读）

### 三条学习轨道
- **Track A｜零代码职场指挥官（推荐纯小白，8 关核心毕业）**：`T1-01..T1-04` → `T2-01..T2-03` → `T3-01`
- **Track B｜AI 工作流与 Agent 搭建者（12 关）**：`T1-01..T1-04`（可跳测）→ `T2-02..T2-04` → `T3-01..T3-05`
- **Track C｜全栈工程与底层进阶（9 关）**：[跳级诊断测验](skills/learn-ai-with-agent/curriculum/placement-test.md) → `T2-04` → `T3-01..T3-05` → `T4-01..T4-03`

### 梯队 1｜提示词与官方配方基本功（零代码）
| 关卡 | 标题 | 预计耗时 | 代码门槛 |
|---|---|---:|---|
| `T1-01` | [告别猜谜：清晰指令与角色设定](skills/learn-ai-with-agent/curriculum/tier1-prompt/T1-01-clear-role.md) | 15 min | 零代码 |
| `T1-02` | [分隔符、结构化输出与格式控制](skills/learn-ai-with-agent/curriculum/tier1-prompt/T1-02-structure-delimiters.md) | 20 min | 零代码 |
| `T1-03` | [少样本示范（Few-Shot）与分步思考（CoT）](skills/learn-ai-with-agent/curriculum/tier1-prompt/T1-03-fewshot-cot.md) | 20 min | 零代码 |
| `T1-04` | [降幻觉、组合配方与搭建个人提示词库](skills/learn-ai-with-agent/curriculum/tier1-prompt/T1-04-hallucination-recipes.md) | 20 min | 零代码 |

### 梯队 2｜大厂系统入门与真实工作流（零代码 → 低代码）
| 关卡 | 标题 | 预计耗时 | 代码门槛 |
|---|---|---:|---|
| `T2-01` | [AI 流畅度与 4D 协作心智（从提问到委派）](skills/learn-ai-with-agent/curriculum/tier2-foundations/T2-01-ai-fluency-4d.md) | 15 min | 零代码 |
| `T2-02` | [看懂 AI 能力边界：Token、上下文与 RAG](skills/learn-ai-with-agent/curriculum/tier2-foundations/T2-02-llm-boundaries-rag.md) | 20 min | 零代码 |
| `T2-03` | [真实工作流提效：写作、调研、营销与自动化](skills/learn-ai-with-agent/curriculum/tier2-foundations/T2-03-work-automation.md) | 25 min | 零代码 |
| `T2-04` | [跨过门槛：看懂 API 配方与零基础改跑小工具](skills/learn-ai-with-agent/curriculum/tier2-foundations/T2-04-api-cookbook-miniapp.md) | 25 min | 低代码（可聊天模拟） |

### 梯队 3｜多 Agent 编排与软件工程实战
| 关卡 | 标题 | 预计耗时 | 代码门槛 |
|---|---|---:|---|
| `T3-01` | [智能体本质：感知—规划—工具调用—记忆循环](skills/learn-ai-with-agent/curriculum/tier3-agents/T3-01-agent-loop-tools.md) | 20 min | 零代码（含可选代码） |
| `T3-02` | [MCP 协议实战：给 AI 接上外部工具与数据](skills/learn-ai-with-agent/curriculum/tier3-agents/T3-02-mcp-protocol.md) | 25 min | 低代码/配置 |
| `T3-03` | [用 Agent 做软件工程：拆需求、写代码与验收闭环](skills/learn-ai-with-agent/curriculum/tier3-agents/T3-03-agent-software-eng.md) | 25 min | 需 Coding Agent（可模拟） |
| `T3-04` | [多 Agent 团队编排：分工、交接与防失控](skills/learn-ai-with-agent/curriculum/tier3-agents/T3-04-multi-agent-orchestration.md) | 25 min | 架构设计 + 可选代码 |
| `T3-05` | [毕业实战：拆解并复刻一个真实 LLM 应用](skills/learn-ai-with-agent/curriculum/tier3-agents/T3-05-capstone-llm-app.md) | 30 min | 可选零代码原型或代码 |

### 梯队 4｜底层内功补齐（Karpathy 路线直觉导学）
| 关卡 | 标题 | 预计耗时 | 代码门槛 |
|---|---|---:|---|
| `T4-01` | [神经网络如何「学会」：直觉理解梯度与反向传播](skills/learn-ai-with-agent/curriculum/tier4-internals/T4-01-backprop-micrograd.md) | 20 min | 直觉零代码 + 可选 Python |
| `T4-02` | [语言模型如何预测下一个字：Embedding 与训练直觉](skills/learn-ai-with-agent/curriculum/tier4-internals/T4-02-language-models-embeddings.md) | 20 min | 直觉零代码 + 可选 Python |
| `T4-03` | [拆开 GPT 黑盒：注意力机制与 Transformer 积木](skills/learn-ai-with-agent/curriculum/tier4-internals/T4-03-transformer-attention.md) | 25 min | 直觉零代码 + 可选 Python |

---

## 课程迭代与共建

本仓库采用 **Curriculum-as-Code** 结构，后续新增关卡（如多模态视频、最新 Agent 协议或行业实战专题）**无需修改 `SKILL.md`**，只需新增关卡文件并在 `curriculum/index.yaml` 注册即可，老用户的进度档案按稳定关卡 ID 向前兼容。

- 查看完整官方资源核验清单：[curriculum/sources.md](skills/learn-ai-with-agent/curriculum/sources.md)
- 查看版本更新日志：[CHANGELOG.md](CHANGELOG.md)
- 参与共建或二次定制：[CONTRIBUTING.md](CONTRIBUTING.md)

## 致谢与许可

- 课程脉络受 `@AYi_AInotes` 整理的 4 梯队 AI 免费学习清单启发，所有延伸学习均指向 Anthropic、Microsoft、Google Cloud、OpenAI、Hugging Face、DAIR.AI、DeepLearning.AI、CrewAI、Andrej Karpathy 等官方开源与免费教育项目。
- 本仓库原创中文微课、教学状态机与配套校验工具采用 [MIT License](LICENSE) 开源。
