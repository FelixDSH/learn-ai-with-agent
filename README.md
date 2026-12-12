# Learn AI With Agent｜给普通人的 AI 指挥官开源伴学 Skill

> **从「手搓执行」到「指挥 AI 与智能体团队」**  
> 一套**人点开 GitHub 就能读、装进 WorkBuddy / Claude Code / Cursor / Qwen Code 或复制到豆包 / DeepSeek / 千问就能开练**的开源中文 AI 闯关课程库。

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
![Zero Scripts](https://img.shields.io/badge/Skill%20Package-Zero%20Scripts%20%7C%20Offline%20Ready-blue)
![Levels](https://img.shields.io/badge/Curriculum-4%20Tiers%20%7C%2017%20Levels-orange)
![Version](https://img.shields.io/badge/Version-v1.1.0-brightgreen)
[![SkillHub](https://img.shields.io/badge/SkillHub-已上架安全过审-006EFF)](https://skillhub.cn/skills/learn-ai-with-agent)

---

## 为什么做这个项目？

网上流传着一份极高质量的 4 梯队 24 项免费 AI 学习清单（涵盖 Anthropic、微软、Google Cloud、OpenAI、Hugging Face、DeepLearning.AI、CrewAI、Karpathy 等顶级开源资源），但普通人收藏之后几乎都会吃灰：

- **门槛混杂**：零代码提示词和 Jupyter / API / PyTorch 混在一起，不知道从哪开始；
- **环境与网络阻力**：动不动要 `git clone`、配 Python、买境外 API Key；
- **缺少实战闭环**：看懂英文教程 ≠ 会把 AI 用进明天的工作里。

如今大多数人手机或电脑上都已经装好了 **WorkBuddy、豆包、DeepSeek、千问、Cursor、Claude Code、Qwen Code** 等软件 Agent——**直接让你自己的 AI 当 1 对 1 私教，在聊天框里 15 分钟一关带你练会。**

### 核心特性
- **100% 零脚本、离线可用**：可安装的 Skill 包（`skills/learn-ai-with-agent/`）内只有纯 Markdown 与 YAML，**没有任何可执行脚本或静态 HTML**，拖进 WorkBuddy 轻松过安全扫描，国内无代理环境也能离线跑通全套核心关卡。
- **零代码亲手封装个人 Skill（`T2-05`）**：学完工作流后，用填空脚手架（[personal-skill-starter.md](skills/learn-ai-with-agent/templates/personal-skill-starter.md)）把你的高频 SOP 封装成标准 `SKILL.md` 并落盘至 `my-skills/<skill-slug>/SKILL.md`，3 步压缩 ZIP 装回 WorkBuddy。
- **5 大按需行业场景包（`scenarios/`）**：覆盖行政通用、自媒体创作、电商门店、销售客服与教育科研，按 3 问画像动态匹配至多 1 份加载，贴合岗位替换沙盒题并保留严苛审计标准（支持随时切换或 `custom` 回退）。
- **双层自适应图形化讲解**：11 篇核心关卡讲义默认内嵌窄幅 ASCII / Mermaid 结构图，手机与终端都能零翻车看懂；7 个旗舰高抽象关卡（`T1-01, T1-02, T2-02, T2-05, T3-01, T3-02, T4-03`）支持回复「画个互动图」按 [visual-card-spec.md](skills/learn-ai-with-agent/templates/visual-card-spec.md) 生成零外网依赖的单文件离线 HTML 交互图解卡（写入 `visuals/`，纯聊天端自动按需降级）。
- **3 问自适应分轨 + 跳级诊断**：自动识别「零代码职场人 / 工作流搭建者 / 开发者」，剪掉无关内容；老手可指定起始梯队跳级直通。
- **聊天框沙盒闯关**：把原本要配环境的互动课改造成「Agent 模拟执行 + 客观评分标准（Rubric）+ 两级卡壳提示 + 禁交成品代指令」，每关强制迁移到你的真实工作任务并沉淀个人模板。
- **全局不丢档 + 防长对话降智**：桌面/开发端统一落盘到全局固定路径 `~/Documents/ai-learning-workspace/`（Windows：`C:/Users/<用户名>/Documents/ai-learning-workspace/`），跨会话不丢档，并每关提醒「新开空白对话继续」防降智省额度；纯聊天端自动输出自带私教规矩的「自包含存档卡」（100% 向后兼容 `v1.0.x` 旧档）。
- **清洗还原官方直链 + 国内平替**：剔除原清单全部推广短链，标明已归档旧仓（如旧版 AutoGen / Anthropic 旧课仓）并替换官方继任入口，同时补齐 `agentskills.io` 与 `skillhub.cn/tutorials` 及国内零门槛平替工具（见 [官方资源清洗总表](skills/learn-ai-with-agent/curriculum/sources.md)）。

---

## 1 分钟安装与开始学习（按你的使用设备选 1 条）

### 方式 1：腾讯 WorkBuddy 等桌面小白首选（SkillHub 一键安装 或 离线 `.zip` 拖入 · 零 Git · 免翻墙）
- **最省事｜SkillHub 官方社区一键安装**（已通过腾讯科恩 + 腾讯云安全双引擎绿色认证）：
  - 直接访问 [SkillHub 官方主页（learn-ai-with-agent）](https://skillhub.cn/skills/learn-ai-with-agent)，或在 **WorkBuddy** 内「专家·技能·连接器 → 技能」市场搜索 **`learn-ai-with-agent`** / **`AI 指挥官开源伴学私教`** 直接点击安装。
- **离线兜底｜本地 `.zip` 上传安装**：
  1. 在本仓库右侧 **Releases** 下载最新的 `learn-ai-with-agent-v1.1.0.zip`（如不便直连 GitHub，也可从作者网盘/社群获取同版离线 `.zip`）；
  2. 打开 **WorkBuddy** → 左侧点击 **「专家·技能·连接器」** → 顶部切换到 **「技能」** → 点击右上角 **「+ 添加技能」** → 选择 **「上传技能」** → **「选择 ZIP 文件」** 选中刚下载的压缩包（1–2 秒通过官方安全扫描显示绿标后点 **「继续安装」** 即完成；若右上角已安装数字短暂延迟，切一下页面即可看到；也可手动解压到 `C:\Users\<你的用户名>\.workbuddy\skills\learn-ai-with-agent\`）；
- **开始与续学**：
  - 新开一个空白对话，发一句：**「带我学 AI」**（或直接大白话问「怎么开始学 AI」），回答 3 个问题即可开练！
  - 学完一关后，下次点「新建任务」直接发 **「继续学AI」**，系统自动从 `C:\Users\<你的用户名>\Documents\ai-learning-workspace\progress.md` 读档接续下一关。

### 方式 2：已装 Git 且网络畅通的桌面端 / 开发者（Claude Code / Cursor / Codex / Qwen Code / Antigravity / WorkBuddy）
```bash
# 推荐：使用标准 skills CLI 一行安装
npx skills add FelixDSH/learn-ai-with-agent

# 备选：手动复制到全局跨 Agent 技能目录
git clone https://github.com/FelixDSH/learn-ai-with-agent.git
cp -r learn-ai-with-agent/skills/learn-ai-with-agent ~/.agents/skills/
```
如果你的 WorkBuddy 本机已安装 Git 且可顺畅访问 GitHub，也可以直接发一句大白话快捷安装：
```text
请帮我安装这个 GitHub 仓库里的 learn-ai-with-agent Skill：
https://github.com/FelixDSH/learn-ai-with-agent
```
安装完成后，在任意新对话里输入 **`带我学AI`**、**`继续学AI`** 或 **`/learn-ai`** 即可触发。

### 方式 3：豆包 / DeepSeek / 千问 / Kimi 手机或网页纯聊天端（10 秒复制 · 零下载 · 免解压）
手机 App 与常规网页聊天端目前无法直接通过 GitHub 链接安装文件夹型 Skill，请直接走极速复制法：
1. 打开 [纯聊天端 10 秒快速启动卡](skills/learn-ai-with-agent/templates/chat-quick-start.md)，复制虚线框里的整段提示词发给 **豆包 / DeepSeek / 千问 / Kimi**；
2. 回答 3 个问题后立刻开练；每学完 1 关，复制 AI 末尾吐出的 **自包含「AI学习存档卡」**，下次学下一关时**新开空白对话粘贴这张卡片**即可无缝续学（防长对话变笨、无需重复贴大文档）。

---

## 4 梯队 17 关完整地图（也可直接在 GitHub 在线阅读）

### 三条学习轨道
- **Track A｜零代码职场指挥官（推荐纯小白，9 关核心毕业）**：`T1-01..T1-04` → `T2-01..T2-03` → `T2-05` → `T3-01`
- **Track B｜AI 工作流与 Agent 搭建者（13 关）**：`T1-01..T1-04`（可跳测）→ `T2-02..T2-05` → `T3-01..T3-05`
- **Track C｜全栈工程与底层进阶（9 关）**：[跳级诊断测验](skills/learn-ai-with-agent/curriculum/placement-test.md) → `T2-04` → `T3-01..T3-05` → `T4-01..T4-03`

### 5 大按需行业场景包（`scenarios/`）
| 场景包 ID | 适用职业与典型高频任务 | 文件 |
|---|---|---|
| `office-general` | 行政、助理、HR、项目协调、综合办公 | [office-general.md](skills/learn-ai-with-agent/scenarios/office-general.md) |
| `content-media` | 自媒体、新媒体、短视频、公众号、小红书、文案编辑 | [content-media.md](skills/learn-ai-with-agent/scenarios/content-media.md) |
| `ecommerce-ops` | 电商、淘宝/抖音电商、门店零售、选品活动运营 | [ecommerce-ops.md](skills/learn-ai-with-agent/scenarios/ecommerce-ops.md) |
| `sales-service` | 销售、客服、售后、商务顾问、私域与客户成功 | [sales-service.md](skills/learn-ai-with-agent/scenarios/sales-service.md) |
| `learning-knowledge` | 老师、教研、培训讲师、学生考研、科研与读书笔记 | [learning-knowledge.md](skills/learn-ai-with-agent/scenarios/learning-knowledge.md) |

### 梯队 1｜提示词与官方配方基本功（零代码）
| 关卡 | 标题 | 预计耗时 | 代码门槛 |
|---|---|---:|---|
| `T1-01` | [告别猜谜：清晰指令与角色设定](skills/learn-ai-with-agent/curriculum/tier1-prompt/T1-01-clear-role.md) | 15 min | 零代码 |
| `T1-02` | [分隔符、结构化输出与格式控制](skills/learn-ai-with-agent/curriculum/tier1-prompt/T1-02-structure-delimiters.md) | 20 min | 零代码 |
| `T1-03` | [少样本示范（Few-Shot）与分步思考（CoT）](skills/learn-ai-with-agent/curriculum/tier1-prompt/T1-03-fewshot-cot.md) | 20 min | 零代码 |
| `T1-04` | [降幻觉、组合配方与搭建个人提示词库](skills/learn-ai-with-agent/curriculum/tier1-prompt/T1-04-hallucination-recipes.md) | 25 min | 零代码 |

### 梯队 2｜大厂系统入门与真实工作流（零代码 → 低代码）
| 关卡 | 标题 | 预计耗时 | 代码门槛 |
|---|---|---:|---|
| `T2-01` | [AI 流畅度与 4D 协作心智（从提问到委派）](skills/learn-ai-with-agent/curriculum/tier2-foundations/T2-01-ai-fluency-4d.md) | 15 min | 零代码 |
| `T2-02` | [看懂 AI 能力边界：Token、上下文与 RAG](skills/learn-ai-with-agent/curriculum/tier2-foundations/T2-02-llm-boundaries-rag.md) | 25 min | 零代码 |
| `T2-03` | [真实工作流提效：写作、调研、营销与自动化](skills/learn-ai-with-agent/curriculum/tier2-foundations/T2-03-work-automation.md) | 25 min | 零代码 |
| `T2-04` | [跨过门槛：看懂 API 配方与零基础改跑小工具](skills/learn-ai-with-agent/curriculum/tier2-foundations/T2-04-api-cookbook-miniapp.md) | 25 min | 低代码（可聊天模拟） |
| `T2-05` | [把高频 SOP 封装成你的第一个个人 Skill](skills/learn-ai-with-agent/curriculum/tier2-foundations/T2-05-personal-skill.md) | 25 min | 零代码 |

### 梯队 3｜多 Agent 编排与软件工程实战
| 关卡 | 标题 | 预计耗时 | 代码门槛 |
|---|---|---:|---|
| `T3-01` | [智能体本质：感知—规划—工具调用—记忆循环](skills/learn-ai-with-agent/curriculum/tier3-agents/T3-01-agent-loop-tools.md) | 25 min | 零代码（含可选代码） |
| `T3-02` | [MCP 协议实战：给 AI 接上外部工具与数据](skills/learn-ai-with-agent/curriculum/tier3-agents/T3-02-mcp-protocol.md) | 25 min | 低代码/配置 |
| `T3-03` | [用 Agent 做软件工程：拆需求、写代码与验收闭环](skills/learn-ai-with-agent/curriculum/tier3-agents/T3-03-agent-software-eng.md) | 25 min | 需 Coding Agent（可模拟） |
| `T3-04` | [多 Agent 团队编排：分工、交接与防失控](skills/learn-ai-with-agent/curriculum/tier3-agents/T3-04-multi-agent-orchestration.md) | 25 min | 架构设计 + 可选代码 |
| `T3-05` | [毕业实战：拆解并复刻一个真实 LLM 应用](skills/learn-ai-with-agent/curriculum/tier3-agents/T3-05-capstone-llm-app.md) | 35 min | 可选零代码原型或代码 |

### 梯队 4｜底层内功补齐（Karpathy 路线直觉导学）
| 关卡 | 标题 | 预计耗时 | 代码门槛 |
|---|---|---:|---|
| `T4-01` | [神经网络如何「学会」：直觉理解梯度与反向传播](skills/learn-ai-with-agent/curriculum/tier4-internals/T4-01-backprop-micrograd.md) | 20 min | 直觉零代码 + 可选 Python |
| `T4-02` | [语言模型如何预测下一个字：Embedding 与训练直觉](skills/learn-ai-with-agent/curriculum/tier4-internals/T4-02-language-models-embeddings.md) | 20 min | 直觉零代码 + 可选 Python |
| `T4-03` | [拆开 GPT 黑盒：注意力机制与 Transformer 积木](skills/learn-ai-with-agent/curriculum/tier4-internals/T4-03-transformer-attention.md) | 25 min | 直觉零代码 + 可选 Python |

---

## 仓库目录结构与共建

```text
skills/learn-ai-with-agent/
├── SKILL.md                  # 伴学私教控制协议（<= 220 行）
├── curriculum/
│   ├── index.yaml            # 3 条轨道、17 关与 5 个场景包注册表
│   ├── placement-test.md     # 跳级诊断测验
│   ├── sources.md            # 官方学习资源清洗总表
│   └── tier1..tier4/         # 17 篇中文闯关微课
├── scenarios/                # 5 个按需加载行业场景包（最多同时读 1 份）
└── templates/                # progress / starter / visual-card-spec / chat-quick-start
```

本仓库采用 **Curriculum-as-Code** 结构，后续新增关卡（如多模态视频、最新 Agent 协议或行业实战专题）**无需修改 `SKILL.md`**，只需新增关卡文件并在 `curriculum/index.yaml` 注册即可，老用户的进度档案按稳定关卡 ID 向前兼容。

- 查看完整官方资源核验清单与国内平替：[curriculum/sources.md](skills/learn-ai-with-agent/curriculum/sources.md)
- 查看版本更新日志：[CHANGELOG.md](CHANGELOG.md)
- 参与共建或二次定制：[CONTRIBUTING.md](CONTRIBUTING.md)

## 致谢与许可

- 课程脉络受 `@AYi_AInotes` 整理的 4 梯队 AI 免费学习清单启发，所有延伸学习均指向 Anthropic、Microsoft、Google Cloud、OpenAI、Hugging Face、DAIR.AI、DeepLearning.AI、CrewAI、Andrej Karpathy 等官方开源与免费教育项目。
- 本仓库原创中文微课、教学状态机与配套校验工具采用 [MIT License](LICENSE) 开源。
