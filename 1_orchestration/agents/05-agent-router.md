# Agent 路由与版本管理文档

> 本文档用于记录当前项目中所有 Agent 的业务范围、版本、状态、路由规则和文件位置。
>
> 使用原则：新增 Agent 必须先登记；变更 Agent 必须保留版本记录；执行任务前必须根据业务场景选择责任 Agent。

---

## 1. 文档目标

本文件解决四个问题：

1. 避免不同业务 Agent 分散在不同会话中，导致后续无法复用。
2. 明确每个 Agent 的业务边界，避免入口 Agent 或 W9 复盘 Agent 被误用。
3. 记录不同版本 Agent 的状态，避免旧版本误用。
4. 为新会话入口 Agent 提供稳定的 Agent 路由依据。

本文件是 Agent 管理层的真相源，不替代具体 Agent 规范文件。

---

## 2. Agent 文件夹约定

### 2.1 推荐目录结构

```text
1_orchestration/agents/
├── 00-orchestrator-main.md
├── 01-workflow-creator.md
├── 02-workflow-extender.md
├── 03-workflow-design-agent.md
├── 04-session-entry-agent.md
├── 05-agent-router.md
├── requirements-manager-agent.md
├── documentation-governance-agent.md
├── w1-competitor-scan-agent.md
├── w2-potential-content-scan-agent.md
├── w3-content-feature-extract-agent.md
├── content-adaptation-agent.md
├── cross-platform-adaptation-agent.md
├── publishing-schedule-agent.md
├── analytics-attribution-agent.md
├── w9-review-agent.md
└── architecture-agent.md
```

### 2.2 命名规则

| 项目 | 规则 | 示例 |
|---|---|---|
| 文件名 | 使用 kebab-case | `session-entry-agent.md` |
| Agent 名称 | 使用清晰业务名 | Session Entry Agent |
| 版本号 | 使用 `v主版本.次版本` | `v1.0` |
| 状态 | 草案 / 可用 / 废弃 / 归档 | 可用 |
| 业务范围 | 必须一句话说明 | 新会话接入、需求分类和路由判断 |

### 2.3 版本管理规则

- 小范围提示词、输出格式、路由规则调整：更新次版本，例如 `v1.0` → `v1.1`。
- 业务边界、职责或执行流程发生明显变化：更新主版本，例如 `v1.0` → `v2.0`。
- 旧版本不直接删除，先标记为“废弃”或“归档”。
- 当前默认使用版本必须在登记表中标记为“可用”。

---

## 3. Agent 总登记表

| Agent ID | Agent 名称 | 当前版本 | 状态 | 业务分类 | 主要职责 | 文件路径 | 默认触发场景 |
|---|---|---|---|---|---|---|---|
| AGENT-001 | Session Entry Agent | v2.0 | 可用 | 项目治理 / Agent 编排 | 新会话接入、上下文恢复、工作流匹配度计算、三种模式判断（执行/迭代/创造）、方案确认 | `1_orchestration/agents/04-session-entry-agent.md` | 每次新会话开始、需求不清晰、需要判断执行路径 |
| AGENT-013 | Workflow Design Agent | v1.0 | 可用 | Agent 编排 / 工作流设计 | 负责未命中需求时的新工作流创造、部分命中时的现有工作流迭代升级 | `1_orchestration/agents/03-workflow-design-agent.md` | 工作流模式匹配为未命中（<30%）或部分命中（30%-89%）时触发 |
| AGENT-002 | Requirements Manager Agent | v0.1 | 待创建 | 项目治理 / 需求管理 | 维护总需求文档、状态、进展和完成同步 | `1_orchestration/agents/requirements-manager-agent.md` | 需求状态更新、优先级调整、需求复盘 |
| AGENT-003 | Documentation Governance Agent | v0.1 | 待创建 | 项目治理 / 文档治理 | 更新索引、README、同步日志和文档一致性检查 | `1_orchestration/agents/documentation-governance-agent.md` | 文档结构变化、索引更新、同步日志维护 |
| AGENT-004 | W1 Competitor Scan Agent | v0.1 | 待创建 | 内容运营 / W1 | 对标账号发现、竞争对手扫描、账号标签更新 | `1_orchestration/agents/w1-competitor-scan-agent.md` | 每周对标账号扫描或账号库更新 |
| AGENT-005 | W2 Potential Content Scan Agent | v0.1 | 待创建 | 内容运营 / W2 | 潜力内容扫描、Top10 内容清单生成 | `1_orchestration/agents/w2-potential-content-scan-agent.md` | 每日选题扫描、热点内容发现 |
| AGENT-006 | W3 Content Feature Extract Agent | v0.1 | 待创建 | 内容运营 / W3 | 内容结构拆解、Hook/CTA/标签提取、模板沉淀 | `1_orchestration/agents/w3-content-feature-extract-agent.md` | 输入内容链接后做结构化拆解 |
| AGENT-007 | Content Adaptation Agent | v0.1 | 待创建 | 内容运营 / W4-W5 | 潜力内容与大 V 内容改编，输出多平台草稿 | `1_orchestration/agents/content-adaptation-agent.md` | 用户选择内容后要求改编 |
| AGENT-008 | Cross-platform Adaptation Agent | v0.1 | 待创建 | 内容运营 / W6 | 将定稿内容改写为不同平台版本 | `1_orchestration/agents/cross-platform-adaptation-agent.md` | 内容定稿后需要平台适配 |
| AGENT-009 | Publishing Schedule Agent | v0.1 | 待创建 | 内容运营 / W7 | 发布排期、提醒、发布计划维护 | `1_orchestration/agents/publishing-schedule-agent.md` | 需要生成或调整发布排期 |
| AGENT-010 | Analytics Attribution Agent | v0.1 | 待创建 | 内容运营 / W8 | 发布数据归因、ROI 分析、平台表现对比 | `1_orchestration/agents/analytics-attribution-agent.md` | 发布后 48h/7d 数据复盘 |
| AGENT-011 | W9 Review Agent | v0.1 | 待创建 | 内容运营 / W9 | 五维复盘、多方案决策、闭环优化建议 | `1_orchestration/agents/w9-review-agent.md` | 每周复盘、异常数据复盘、策略优化 |
| AGENT-012 | Architecture Agent | v0.1 | 待创建 | 技术架构 | Trae、Notion、自动化规则和字段结构设计 | `1_orchestration/agents/architecture-agent.md` | 架构设计、自动化规则或数据库字段调整 |

---

## 4. 路由决策规则

### 4.1 先判断是否需要 Session Entry Agent

以下情况必须先走 Session Entry Agent：

1. 新会话的首个项目需求。
2. 用户需求跨越多个文档或多个 Agent。
3. 用户只描述目标，没有说明具体执行路径。
4. 需求可能影响总需求文档、项目索引或 Agent 路由。
5. 需要先给用户方案并等待确认。

以下情况可以跳过 Session Entry Agent：

1. 用户明确要求查看某个已知文档。
2. 用户明确要求继续某个已登记任务，并且路由清晰。
3. 用户只做纯咨询，不产生项目文件变更。

### 4.2 按业务场景路由

| 用户意图 | 首选 Agent | 必读文档 | 主要更新位置 |
|---|---|---|---|
| 登记新需求、拆解需求、确认执行方案 | Session Entry Agent | `2_ledgers/requirements_log.md`, `1_orchestration/agents/04-session-entry-agent.md` | `2_ledgers/requirements_log.md` |
| 更新需求状态、整理进展 | Requirements Manager Agent | `2_ledgers/requirements_log.md` | `2_ledgers/requirements_log.md` |
| 更新目录、README、同步日志 | Documentation Governance Agent | `README.md`, `2_ledgers/dev_log.md` | 对应索引和同步日志 |
| 设计或调整 Agent | Session Entry Agent / Documentation Governance Agent | `1_orchestration/agents/05-agent-router.md`, 对应 Agent 文件 | `1_orchestration/agents/` |
| W1 对标账号扫描 | W1 Competitor Scan Agent | `1_orchestration/workflows/WF-0002-competitor-scan.md`, `specs/legacy-tag-system.md` | 对标账号库或工作流文档 |
| W2 潜力内容扫描 | W2 Potential Content Scan Agent | `1_orchestration/workflows/WF-0003-potential-content-scan.md` | 潜力内容清单 |
| W3 内容拆解 | W3 Content Feature Extract Agent | `1_orchestration/workflows/WF-0004-content-feature-extract.md` | 内容拆解卡片、模板库 |
| W4/W5 内容改编 | Content Adaptation Agent | `1_orchestration/workflows/WF-0005-potential-content-adaptation.md`, `1_orchestration/workflows/WF-0006-influencer-content-adaptation.md` | 多平台内容草稿 |
| W6 平台适配 | Cross-platform Adaptation Agent | `1_orchestration/workflows/WF-0007-cross-platform-adaptation.md` | 多平台适配版本 |
| W7 发布排期 | Publishing Schedule Agent | `1_orchestration/workflows/WF-0008-multiplatform-publishing.md` | 排期表、提醒规则 |
| W8 数据归因 | Analytics Attribution Agent | `1_orchestration/workflows/WF-0009-cross-platform-analytics.md` | 数据复盘报告 |
| W9 系统复盘 | W9 Review Agent | `1_orchestration/workflows/WF-0010-review-agent.md`, W1-W8 输出 | 复盘决策历史、策略更新 |
| Trae / Notion 架构调整 | Architecture Agent | `1_orchestration/README-legacy-orchestration-architecture.md`, `specs/legacy-notion-architecture.md` | 架构文档、字段设计 |

---

## 5. Agent 使用边界

### 5.1 Session Entry Agent 的边界

Session Entry Agent 只负责：

- 理解用户需求。
- 判断请求类型。
- 登记或定位需求 ID。
- 输出文档路由和 Agent 路由。
- 给出执行方案并等待用户确认。
- 在必要时把任务交接给业务 Agent。

Session Entry Agent 不负责：

- 替代 W1-W9 执行业务工作流。
- 替代 W9 做内容运营复盘。
- 擅自扩展用户未要求的项目管理功能。
- 在用户未确认时执行大范围文件修改。

### 5.2 W9 Review Agent 的边界

W9 Review Agent 是内容运营系统的大脑，负责 W1-W8 的复盘和优化，不负责项目级需求接入。

### 5.3 Documentation Governance Agent 的边界

Documentation Governance Agent 负责项目文档结构和一致性，不直接设计内容运营策略。

---

## 6. 新增 Agent 登记模板

```markdown
### AGENT-XXX：Agent 名称

- Agent ID：AGENT-XXX
- Agent 名称：
- 当前版本：v0.1
- 状态：草案 / 可用 / 废弃 / 归档
- 业务分类：
- 主要职责：
- 不负责事项：
- 文件路径：`agents/example-agent.md`
- 必读文档：
  - `path/to/doc.md`
- 默认触发场景：
- 输出格式：
- 版本记录：
  - YYYY-MM-DD：v0.1 初稿
```

---

## 7. 版本记录

| 日期 | 版本 | 更新内容 |
|---|---|---|
| 2026-06-20 | v1.0 | 建立 Agent 路由与版本管理文档；登记 Session Entry Agent 与后续待创建业务 Agent |
