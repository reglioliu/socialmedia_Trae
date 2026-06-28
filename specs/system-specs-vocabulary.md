# 📚 系统规范与统一词汇表 v2.0

| 字段 | 值 |
|------|-----|
| **版本** | v2.0 |
| **来源** | `00-global-constraints.md`, `legacy-session-intake-protocol.md`, `legacy-index.md`, `legacy-notion-architecture.md` |
| **路由ID** | SYS-SPEC-001 |
| **联动文档** | `tag-system.md`, `rules-memory-mechanism.md` |

---

## 0. 🔗 联动更新规则

> **来源路由**：`00-global-constraints.md` §5, `legacy-index.md` §6

### 0.1 强制联动触发条件

| 本文档变更内容 | 必须联动更新的文档 | 检查项 | 不更新后果 |
|--------------|-------------------|--------|----------|
| 核心术语定义变更 | `tag-system.md`, `rules-memory-mechanism.md`, 全部Agent文档 | 术语一致性检查 | 理解歧义、执行错误 |
| 全局约束原则修改 | `1_orchestration/agents/` 全部Agent, `1_orchestration/workflows/` 全部工作流 | 执行逻辑复核 | 违反系统设计原则 |
| 命名规范变更 | 全项目所有文件 | 文件/ID命名扫描 | 路径错误、引用失效 |
| 四阶段生命周期调整 | `00-orchestrator-main.md`, `04-session-entry-agent.md` | 执行流程验证 | 编排逻辑混乱 |
| 架构层数定义变化 | `README.md`, 所有工作流文档 | 文档结构一致性检查 | 新会话认知混乱 |
| 数据结构字段变更 | `legacy-notion-architecture.md`, W1-W9工作流 | 数据兼容测试 | 数据解析失败 |

### 0.2 每次更新必做检查清单

- [ ] 所有核心术语的同义词已在本文档中标记为"禁止使用"
- [ ] 本文件版本号已升级
- [ ] 版本历史记录已填写
- [ ] 联动文档清单已确认
- [ ] 联动文档更新任务已分配

---

## 1. 🌐 全局约束定义

> **来源路由**：`00-global-constraints.md` §1-§4

### 1.1 四大核心约束原则

| 约束ID | 约束名称 | 核心定义 | 违反后果 | 检测方式 |
|--------|---------|---------|---------|---------|
| C-001 | **用户无感原则** | 系统自动完成上下文恢复、状态同步、记忆写入，用户无需主动操作 | 用户体验下降，觉得"麻烦" | 用户反馈收集 |
| C-002 | **一次确认原则** | 任何执行方案只向用户确认一次，确认后全自动执行，不再打断 | 用户确认疲劳 | 确认次数统计 |
| C-003 | **状态原子性原则** | 任何操作要么完全成功，要么完全回滚，不允许中间状态 | 状态不一致，数据混乱 | 状态机校验 |
| C-004 | **工作流可复用原则** | 工作流设计必须通用化，不绑定具体单次任务内容 | 工作流爆炸，难以维护 | 代码审查 |

### 1.2 异常阈值（仅以下情况可打断用户）

| 阈值ID | 触发条件 | 优先级 | 处理方式 |
|--------|---------|-------|---------|
| T-001 | 重要文件被覆盖或删除 | P0 | 立即暂停，请求用户确认 |
| T-002 | 检测到敏感信息泄露风险 | P0 | 立即终止，上报安全记录 |
| T-003 | 用户需求存在明显矛盾或歧义 | P1 | 暂停执行，澄清需求 |
| T-004 | 预估执行时间超过30分钟 | P1 | 拆分任务，分阶段确认 |
| T-005 | 同一错误重试2次仍失败 | P1 | 请求用户介入或调整方案 |

---

## 2. 🏗️ 系统架构规范

> **来源路由**：`00-global-constraints.md` §2, `legacy-index.md` §1, `legacy-delivery-overview.md` §2

### 2.1 六层架构体系 (JSON格式)

```json
{
  "architecture": {
    "version": "v2.0",
    "layers": [
      {
        "layerId": "L1",
        "name": "核心架构层",
        "purpose": "定义系统底层规范与约束",
        "docs": ["system-specs-vocabulary.md", "tag-system.md", "rules-memory-mechanism.md"],
        "changeFrequency": "低",
        "changeApproval": "需要W9复盘确认"
      },
      {
        "layerId": "L2",
        "name": "工作流详细层",
        "purpose": "定义W1-W9具体执行步骤",
        "docs": ["1_orchestration/workflows/W1-W9.md"],
        "changeFrequency": "中",
        "changeApproval": "需要Session Entry Agent确认"
      },
      {
        "layerId": "L3",
        "name": "实施与路线图层",
        "purpose": "定义落地执行计划与里程碑",
        "docs": ["2_ledgers/dev_status.md", "README.md"],
        "changeFrequency": "中",
        "changeApproval": "需要用户确认"
      },
      {
        "layerId": "L4",
        "name": "知识库与模板层",
        "purpose": "沉淀可复用的内容模板与案例",
        "docs": ["1_orchestration/skills/"],
        "changeFrequency": "高",
        "changeApproval": "Agent自动更新"
      },
      {
        "layerId": "L5",
        "name": "需求治理与会话接入层",
        "purpose": "新会话入口、需求分类、上下文恢复",
        "docs": ["1_orchestration/agents/04-session-entry-agent.md", "2_ledgers/requirements_log.md"],
        "changeFrequency": "低",
        "changeApproval": "需要Orchestrator确认"
      },
      {
        "layerId": "L6",
        "name": "Agent管理层",
        "purpose": "Agent定义、路由、版本管理",
        "docs": ["1_orchestration/agents/05-agent-router.md"],
        "changeFrequency": "中",
        "changeApproval": "需要Orchestrator确认"
      }
    ],
    "dependencyFlow": "L1 → L2 → L3 → L4 → L5 → L6",
    "updateRule": "下层变更必须评估对上层的影响，严格按联动规则执行"
  }
}
```

### 2.2 四阶段生命周期硬边界

| 阶段ID | 阶段名称 | 核心动作 | 输入 | 输出 | 不可跨越边界 |
|--------|---------|---------|------|------|------------|
| P1 | 记忆恢复与需求识别 | 读取5个必选文档，解析用户意图 | 用户原始需求 + 历史记忆 | 需求分类结果 + 上下文摘要 | 必须完成才能进入P2 |
| P2 | 大路由锁定与精准匹配 | 工作流匹配度计算 + Agent路由 | P1输出 + 工作流库 | 匹配结果 + 执行模式判定 | 必须完成才能进入P3 |
| P3 | 方案确认与执行 | 输出方案→用户确认→执行 | P2输出 + 用户确认 | 执行结果 + 交付物 | 无用户确认不得执行 |
| P4 | 复盘与归档 | 写入记忆 + 同步状态 + W9复盘 | P3输出 | 复盘报告 + 经验沉淀 | 必须完成才算任务结束 |

### 2.3 工作流匹配度算法规范

```json
{
  "matchingAlgorithm": {
    "version": "v2.0",
    "layers": [
      {
        "name": "需求分类匹配",
        "weight": 0.40,
        "method": "一级分类完全匹配得100%，二级分类匹配按相似度加权",
        "threshold": 70
      },
      {
        "name": "关键词指纹匹配",
        "weight": 0.35,
        "method": "TF-IDF余弦相似度，核心关键词加权2倍",
        "threshold": 50
      },
      {
        "name": "输出交付物匹配",
        "weight": 0.25,
        "method": "预期交付物与历史工作流交付物类型匹配度",
        "threshold": 40
      }
    ],
    "finalScoreFormula": "Σ(每层得分 × 权重)",
    "modeThresholds": {
      "execute": 90,
      "iterate_high": 60,
      "iterate_low": 30,
      "create": 0
    }
  }
}
```

---

## 3. 📖 统一词汇表

> **来源路由**：`00-global-constraints.md` §1, `legacy-index.md` §1-§2

### 3.1 核心术语表（含禁止同义词）

| 术语ID | 标准术语 | 标准定义 | 适用范围 | **禁止使用的同义词** | 来源文档 |
|--------|---------|---------|---------|-------------------|---------|
| TERM-001 | **Orchestrator** | 主编排Agent，负责四阶段生命周期调度 | 全系统 | 主编排、调度器、主控 | `00-global-constraints.md` |
| TERM-002 | **Workflow** | 工作流，标准化的任务执行序列 | 工作流层 | 流程、步骤、SOP | `00-global-constraints.md` |
| TERM-003 | **Ledger** | 账本，持久化状态记录的文档 | 账本层 | 记录、日志、台账 | `00-global-constraints.md` |
| TERM-004 | **Requirement** | 需求，用户提出的任务或问题 | 需求治理层 | 任务、问题、请求 | `00-global-constraints.md` |
| TERM-005 | **Iteration** | 迭代，一次完整的执行周期 | 全系统 | 轮次、回合、执行 | `00-global-constraints.md` |
| TERM-006 | **Phase** | 阶段，四阶段生命周期的一步 | 全系统 | 步骤、环节、流程 | `00-global-constraints.md` |
| TERM-007 | **Context Recovery** | 上下文恢复，新会话启动时的记忆读取过程 | 会话接入层 | 记忆恢复、状态读取、历史回溯 | `legacy-session-intake-protocol.md` |
| TERM-008 | **Session Entry Agent** | 会话入口Agent，新会话的第一个处理者 | Agent层 | 入口Agent、接待Agent、首责Agent | `legacy-session-intake-protocol.md` |
| TERM-009 | **Matching Score** | 匹配度，需求与工作流的契合程度 | 工作流层 | 相似度、契合度、匹配程度 | `legacy-delivery-overview.md` |
| TERM-010 | **Execution Mode** | 执行模式，四种模式之一（执行/迭代/创造/归档） | 全系统 | 处理模式、运行模式、执行策略 | `legacy-delivery-overview.md` |
| TERM-011 | **W9 Review Agent** | W9复盘Agent，负责执行后复盘与经验沉淀 | Agent层 | 复盘Agent、W9、回顾Agent | `legacy-index.md` |
| TERM-012 | **Atomic State** | 原子状态，要么完全成功要么完全失败 | 全系统 | 状态一致性、事务性、原子性 | `00-global-constraints.md` |

### 3.2 标签体系术语枚举

| 术语 | L0完整枚举 | L1完整枚举 | 来源 |
|-----|-----------|-----------|------|
| L0流量赛道 | AI工具实操, 生产力与系统, 职业与副业焦虑, 认知与心力成长, 身份叙事Vlog, AI热点资讯, 人性成长专类 | - | `tag-system.md` §2 |
| L1内容轴 | - | 效率工具测评, 完整工作流拆解, 笔记与知识管理, 个人操作系统, 职业困境破解, 副业项目测评, 认知升级模型, 心态与情绪管理, 成长记录Vlog, 行业热点解读, 人性洞察专题, 反焦虑真实叙事, 情感与亲密关系, 社交与沟通技巧, 财商与金钱心理, 自我成长方法论 | `tag-system.md` §3 |

### 3.3 实体标签分类JSON

```json
{
  "entityCategories": [
    "LLM模型", "图像工具", "视频工具", "办公AI", "自动化工具",
    "海外工具", "概念", "国内人群画像", "海外用户画像"
  ]
}
```

---

## 4. 💾 数据结构规范

> **来源路由**：`legacy-notion-architecture.md` §2-§4, `legacy-archive/ai-human-growth-orchestration-architecture.md` §2

### 4.1 Notion Database 完整定义

```json
{
  "databases": [
    {
      "id": "account-dim",
      "name": "对标账号维度表",
      "purpose": "存储竞品账号的完整画像",
      "fields": {
        "基础信息": ["account_id", "account_name", "platform", "follower_count", "update_frequency"],
        "内容DNA": ["l0_distribution", "l1_distribution", "l2_top_templates", "signature_hooks", "resident_entities"],
        "商业标签": ["commercial_maturity", "monetization_mode", "cross_platform_distribution"]
      },
      "sourceWorkflow": "W1",
      "updateFrequency": "每周"
    },
    {
      "id": "video-fact-light",
      "name": "潜力内容库（轻量版）",
      "purpose": "W2扫描发现的高潜力内容",
      "fields": {
        "内容基本信息": ["video_id", "source_account", "publish_time", "platform", "original_url"],
        "标签体系": ["l0_tag", "l1_tags", "l2_template", "entity_tags", "hook_type"],
        "适配评估": ["adaptation_score", "platform_fitness", "positioning_match", "trend_lifecycle", "obsolescence_risk"]
      },
      "sourceWorkflow": "W2",
      "updateFrequency": "每日"
    },
    {
      "id": "video-fact-full",
      "name": "内容分析库（完整版）",
      "purpose": "W3深度拆解后的内容特征",
      "fields": {
        "核心标签": ["l0_l1_l2_complete", "entity_extraction", "platform_tags", "timeliness_tags", "monetization_tags"],
        "数据指标": ["view_count", "like_rate", "comment_rate", "share_rate", "favorites_rate"],
        "内容拆解": ["opening_hook", "core_structure", "ending_CTA", "golden_sentences", "adaptation_suggestions"]
      },
      "sourceWorkflow": "W3",
      "updateFrequency": "按需"
    },
    {
      "id": "publishing-schedule",
      "name": "内容发布排期表",
      "purpose": "W6-W7排期管理",
      "fields": ["content_id", "planned_date", "platforms", "status", "published_url", "responsible_person"],
      "sourceWorkflow": "W6-W7",
      "updateFrequency": "每日"
    },
    {
      "id": "data-review",
      "name": "数据复盘库",
      "purpose": "W8-W9数据归因与复盘",
      "fields": ["content_id", "platform_metrics", "comparison_group", "root_cause_analysis", "action_items", "lessons_learned"],
      "sourceWorkflow": "W8-W9",
      "updateFrequency": "每周"
    }
  ]
}
```

### 4.2 Trae 自动化规则配置

```json
{
  "automationRules": [
    {
      "ruleId": "AUTO-001",
      "name": "每日W2潜力内容扫描",
      "trigger": "每天 09:00",
      "action": "执行W2工作流，扫描10个对标账号",
      "output": "更新潜力内容库",
      "notification": "发现评分>80的内容时提醒"
    },
    {
      "ruleId": "AUTO-002",
      "name": "待办状态驱动下游",
      "trigger": "W4审核通过时",
      "action": "自动创建W6和W7任务",
      "output": "跨平台适配与发布排期",
      "notification": "排期创建完成后通知运营"
    },
    {
      "ruleId": "AUTO-003",
      "name": "发布时间提醒",
      "trigger": "计划发布时间前24小时",
      "action": "检查内容准备状态，发送提醒",
      "output": "待办提醒通知",
      "notification": "状态异常时升级提醒"
    },
    {
      "ruleId": "AUTO-004",
      "name": "发布后48小时追踪",
      "trigger": "内容发布后48小时",
      "action": "自动抓取平台数据，生成初步报告",
      "output": "初期数据表现报告",
      "notification": "数据异常波动时预警"
    },
    {
      "ruleId": "AUTO-005",
      "name": "发布后7天最终归因",
      "trigger": "内容发布后7天",
      "action": "执行W8完整归因，触发W9复盘",
      "output": "最终归因报告 + 复盘记录",
      "notification": "复盘完成后同步全团队"
    }
  ]
}
```

---

## 5. 📁 文件与ID命名规范

> **来源路由**：`00-global-constraints.md` §3

### 5.1 文件命名规则

| 文件类型 | 命名格式 | 示例 | 存储位置 |
|---------|---------|------|---------|
| Agent文档 | `XX-agent-name.md` (XX为两位序号) | `04-session-entry-agent.md` | `1_orchestration/agents/` |
| 工作流文档 | `WF-XXXX-name.md` (XXXX为四位序号) | `WF-0001-project-governance.md` | `1_orchestration/workflows/` |
| 账本文件 | `{purpose}.md` | `dev_log.md`, `dev_status.md` | `2_ledgers/` |
| 规范文档 | `{purpose}.md` | `tag-system.md` | `specs/` |
| 备份文件 | `YYYYMMDD-{purpose}/` | `20260621-legacy-files/` | `backup/` |

### 5.2 ID命名规则

| ID类型 | 命名格式 | 示例 |
|--------|---------|------|
| 需求ID | `REQ-{MMDD}-{三位序号}` | `REQ-0621-001` |
| 迭代ID | `ITER-{YYYYMMDD}-{三位序号}` | `ITER-20260621-001` |
| Agent ID | `AGENT-{三位序号}` | `AGENT-004` |
| 工作流ID | `WF-{四位序号}` | `WF-0001` |
| 任务ID | `T-{三位序号}` | `T-001` |
| 术语ID | `TERM-{三位序号}` | `TERM-001` |
| 约束ID | `C-{三位序号}` | `C-001` |
| 规则ID | `R-{三位序号}` | `R-001` |

### 5.3 项目目录树标准结构

```
media_数据布道者/
├── 1_orchestration/
│   ├── agents/          # L6 Agent管理层
│   ├── workflows/       # L2 工作流详细层
│   └── skills/          # L4 知识库与模板层
├── 2_ledgers/           # L3 实施与账本层
│   ├── dev_log.md
│   ├── dev_status.md
│   └── requirements_log.md
├── specs/               # L1 核心架构层
│   ├── tag-system.md
│   ├── system-specs-vocabulary.md
│   ├── rules-memory-mechanism.md
│   └── specs_backup/    # 冗余文件归档
├── backup/              # 备份归档
└── README.md            # 项目总览
```

---

## 6. 📝 版本历史

| 版本 | 日期 | 变更内容 | 变更人 | 关联联动文档 |
|------|------|---------|-------|------------|
| v2.0 | 2026-06-21 | 整合00-global-constraints.md、legacy-notion-architecture.md、legacy-index.md、legacy-session-intake-protocol.md，新增JSON结构化定义，统一术语体系与命名规范 | 系统整合 | tag-system.md, rules-memory-mechanism.md |
| v1.0 | 2026-06-01 | 初始全局约束版本 | 系统初始化 | 00-global-constraints.md |

---

*本文档为系统规范的唯一真相源，任何术语定义、约束原则、数据结构的变更必须在此文档记录，并按§0执行联动同步。*
