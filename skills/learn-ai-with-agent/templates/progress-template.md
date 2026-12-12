# AI 学习进度档案（Progress Template）

> 本文件由 `learn-ai-with-agent` Skill 自动维护。所有关卡按稳定 ID 记录，`v1.1.0` 100% 向后兼容 `v1.0.x` 旧存档（读入缺少 `当前场景包` / `场景包` 字段的旧档时默认记 `custom` 并无阻断续学）。

## 模式 A：本地文件档案格式（固定保存至全局目录 `~/Documents/ai-learning-workspace/progress.md`）

- **Windows 显式路径**：`C:/Users/<用户名>/Documents/ai-learning-workspace/progress.md`
- **macOS / Linux 路径**：`~/Documents/ai-learning-workspace/progress.md`
- **兜底路径**（若当前环境无权写入 `Documents`）：`~/.learn-ai-with-agent/progress.md`
- **严禁默认写入相对路径 `./ai-learning-workspace/`**（WorkBuddy 等客户端每次新建任务都会生成一次性时间戳目录，写相对路径必导致跨会话丢档）。
- **个人资产目录约定**（均位于上述同一全局工作区下）：
  - `my-toolkit/`：各关沉淀的提示词与工作流模板（`{关卡ID}-{简短英文名}.md`）；
  - `my-skills/`：`T2-05` 产出的个人 Skill 文件夹（`<skill-slug>/SKILL.md`）；
  - `visuals/`：按需生成的离线互动图解卡（`{关卡ID}-{slug}.html`；**严禁写入 `SKILL.md` 安装目录或代码仓库**）。

```markdown
# 我的 AI 指挥官学习档案

- curriculum_version: 1.1.0
- 当前轨道: Track A｜零代码职场指挥官
- 当前场景包: office-general（或 custom / content-media / ecommerce-ops / sales-service / learning-knowledge）
- 我的角色与高频痛点: <例如：电商运营，每周要汇总 20 条商品差评给老板看>
- 编程基础: 零代码 / 低代码 / 开发者
- 每次学习时长: 15 分钟
- 当前所在关卡: T1-01
- 已通关关卡: []
- 最近更新时间: YYYY-MM-DD

## 我的卡点与偏好（供 Agent 自适应调难度）
- <例如：喜欢结合电商/运营案例举例子；写约束时容易漏掉字数与禁用词；纯文本图解优先>

## 已沉淀的个人工具资产（保存于 `~/Documents/ai-learning-workspace/my-toolkit/`、`my-skills/` 与 `visuals/`）
| 关卡 | 产出物 | 完整绝对路径 | 可解决的工作问题 |
|---|---|---|---|
| T1-01 | 差评周报指令模板 | `C:/Users/<用户名>/Documents/ai-learning-workspace/my-toolkit/T1-01-negative-review-prompt.md` | 1 分钟生成结构化周报 |
| T2-05 | 个人周报整理 Skill | `C:/Users/<用户名>/Documents/ai-learning-workspace/my-skills/weekly-report-helper/SKILL.md` | 一句触发词自动汇总周报 |

## 学习记录
| 日期 | 关卡 | 状态 | 关键收获 / 下次重点 |
|---|---|---|---|
| YYYY-MM-DD | T1-01 | 进行中 | 完成第 1 题，下次做工作迁移 |
```

---

## 模式 B：纯聊天端自包含存档卡（豆包 / DeepSeek / 千问 App 或网页聊天框）

每轮学习结束或暂停时，Agent 必须在回复最末尾输出下面这段**自包含存档卡**（自带极简私教规矩，新开空白对话只需整段粘贴这一小块就能无缝续学，无需重新贴整份大文档；`v1.0.x` 不含 `场景包` 的旧卡照常可读）：

```text
=== AI学习存档卡（新开空白对话直接整段粘贴即可续学）===
[私教规矩] 按4拍带练(1讲义图解+沙盒题停等→2模拟+严苛打分不吐答案→3真实工作迁移→4收束+输出本卡)；禁交成品代指令；每关只讲1个核心主题，零代码不提Python/Git。
版本: 1.1.0 | 轨道: Track A（零代码职场） | 场景包: <场景包ID或custom>
画像: <职业/痛点> | 编程: <零代码/低代码/开发> | 节奏: <15min/30min>
已通关: T1-01, T1-02 | 已沉淀模板: 差评周报模板, 个人周报Skill
当前关: T1-03（状态：已完成沙盒题，待做工作迁移） | 偏好与卡点: <简记1句>
下次动作: 直接进入 T1-03 真实工作迁移任务
====================================================
```
