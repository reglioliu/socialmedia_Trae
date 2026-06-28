# 🔮 AI + 人性成长内容运营系统：总索引

> **版本**: V2.0
> **最后更新**: 2026-06-20
> **系统状态**: 架构设计完成 ✅，准备进入实施阶段

---

## 📑 目录导航

### 🏗️ 第一层：核心架构文档

| 序号 | 类型 | 文档 | 路径 | 核心内容 | 依赖 |
|-----|------|------|------|---------|------|
| 1.1 | 🔷 基础规范 | **标签体系定义** | `01-core/tag-system.md` | L0/L1/L2三级标签 + 实体/表现/变现/时效性标签（共9大类） | 无（基础中的基础） |
| 1.2 | 🔷 基础规范 | **工作流总览** | `01-core/workflow-overview.md` | W1-W9 9个端到端工作流的完整定义 | 标签体系 |
| 1.3 | 🔷 技术架构 | **编排引擎架构** | `01-core/orchestration-architecture.md` | Trae Agent编排 + 自动化规则 + W9闭环引擎 | 标签体系 + 工作流总览 |
| 1.4 | 🔷 技术架构 | **Notion知识库架构** | `01-core/notion-architecture.md` | 6个Database字段设计 + 自动化规则配置 | 上述三者 |

---

### 📋 第二层：工作流详细实现

| 序号 | 工作流 | 路径 | 触发方式 | 输入 | 输出 |
|-----|-------|------|---------|------|------|
| 2.1 | **W1 竞争对手扫描** | `02-workflows/w1-competitor-scan.md` | 每周一 09:00 自动化触发 | 平台数据 | 对标账号标签库更新 |
| 2.2 | **W2 潜力内容扫描** | `02-workflows/w2-potential-content-scan.md` | 每日 09:00 自动化触发 | 对标账号库 | Top10潜力内容清单 |
| 2.3 | **W3 内容特征提取** | `02-workflows/w3-content-feature-extract.md` | W1/W2后自动触发或手动 | 内容URL | 内容拆解卡片 + 模板库更新 |
| 2.4 | **W4 潜力内容改编** | `02-workflows/w4-potential-content-adaptation.md` | W2人工选中后触发 | 潜力内容 + 账号定位 | 4平台内容稿（草稿） |
| 2.5 | **W5 大V内容改编** | `02-workflows/w5-influencer-content-adaptation.md` | 手动触发 | 大V爆款内容 | 4平台内容稿 + 差异化说明 |
| 2.6 | **W6 跨平台适配改写** | `02-workflows/w6-cross-platform-adaptation.md` | W4/W5定稿后自动 | 定稿内容 | 适配后内容 + 调整清单 |
| 2.7 | **W7 多平台发布排期** | `02-workflows/w7-multiplatform-publishing.md` | W6定稿后自动 | 多版本内容 | 排期表 + 自动提醒 |
| 2.8 | **W8 跨平台数据归因** | `02-workflows/w8-cross-platform-analytics.md` | 发布后48h/7d自动 | 发布数据 | 数据复盘报告 + 策略更新 |
| 2.9 | **W9 复盘Agent ⭐** | `02-workflows/w9-review-agent.md` | 每周一/W8完成后/异常触发 | 全链路数据 | 五维分析 + 多方案决策 + 闭环优化 |

---

### 🚀 第三层：实施与路线图

| 序号 | 类型 | 文档 | 路径 | 核心内容 |
|-----|------|------|------|---------|
| 3.1 | 🟢 实施指南 | **系统实施路线图** | `03-implementation/roadmap.md` | 4阶段实施计划 + 本周行动清单 + 里程碑检查点 |
| 3.2 | 🟢 实施指南 | **快速启动指南** | `03-implementation/quickstart-guide.md` | 第一天到第一周的详细操作步骤 |
| 3.3 | 🔧 运维手册 | **系统运维SOP** | `03-implementation/operations-manual.md` | 日常运维 + 异常排查 + 版本升级流程 |
| 3.4 | 🔧 运维手册 | **联动同步日志** | `03-implementation/sync-log.md` | 标签体系与工作流的强制同步机制 + 变更记录 |

---

### 📚 第四层：知识库与模板

| 序号 | 类型 | 文档 | 路径 | 核心内容 |
|-----|------|------|------|---------|
| 4.1 | 📝 模板库 | **标题公式模板库** | `04-knowledge/templates/title-formulas.md` | 按L0/L2分类的爆款标题公式集合 |
| 4.2 | 📝 模板库 | **开头Hook模板库** | `04-knowledge/templates/hook-templates.md` | 按Hook类型分类的高转化开头模板 |
| 4.3 | 📝 模板库 | **结尾CTA模板库** | `04-knowledge/templates/cta-templates.md` | 按行动指令分类的CTA模板 |
| 4.4 | 📊 案例库 | **最佳实践案例库** | `04-knowledge/cases/best-practices.md` | 高ROI内容案例拆解 + 可复用模式 |
| 4.5 | 📊 案例库 | **复盘决策历史** | `04-knowledge/cases/review-history.md` | W9历次复盘决策记录 + 效果追踪 |

---

### 🔮 第五层：需求治理与会话接入

| 序号 | 类型 | 文档 | 路径 | 核心内容 |
|-----|------|------|------|---------|
| 5.1 | 🟣 需求治理 | **总需求文档** | `05-requirements/MASTER-REQUIREMENTS.md` | 所有需求的登记、分类、状态追踪、关联文档和责任Agent |
| 5.2 | 🟣 需求治理 | **新会话接入协议** | `05-requirements/session-intake-protocol.md` | 用户标准Prompt五要素格式、上下文恢复必读读档流程、三层工作流匹配度算法、三种执行模式（执行/迭代/创造）阈值与流程定义 |

---

### 🤖 第六层：Agent管理层

| 序号 | 类型 | 文档 | 路径 | 核心内容 |
|-----|------|------|------|---------|
| 6.1 | 🟣 Agent管理 | **Agent路由与版本管理** | `agents/agent-router.md` | 所有Agent的登记、ID、名称、版本、状态、业务范围、职责、默认触发场景和文件路径 |
| 6.2 | 🟣 Agent管理 | **Session Entry Agent** | `agents/session-entry-agent.md` | 新会话入口Agent v2.0规范：上下文恢复、工作流匹配、三种模式判断、路由决策和方案确认 |
| 6.3 | 🟣 Agent管理 | **Workflow Design Agent** | `agents/workflow-design-agent.md` | 工作流设计与迭代专家：匹配度计算算法、创造模式执行流程、迭代模式五条铁律和完成标准 |

---

## 🔗 六层架构完整依赖关系图谱

```mermaid
graph TD
    %% 第五层：需求治理
    A1[总需求文档] --> B1[新会话接入协议]
    
    %% 第六层：Agent管理
    B1 --> C1[Session Entry Agent]
    B1 --> C2[Agent路由与版本管理]
    C2 --> C3[Workflow Design Agent]
    
    %% 第一层：核心架构
    C3 --> D1[标签体系定义]
    C3 --> D2[工作流总览]
    D1 --> D3[编排引擎架构]
    D1 --> D4[Notion知识库架构]
    
    %% 第二层：工作流
    D2 --> E1[W1 竞争对手扫描]
    D2 --> E2[W2 潜力内容扫描]
    D2 --> E3[W3 内容特征提取]
    D2 --> E4[W4 潜力内容改编]
    D2 --> E5[W5 大V内容改编]
    D2 --> E6[W6 跨平台适配]
    D2 --> E7[W7 发布排期]
    D2 --> E8[W8 数据归因]
    D2 --> E9[W9 复盘Agent]
    
    %% 第三层：实施
    E9 --> F1[实施路线图]
    E9 --> F2[联动同步日志]
    
    %% 第四层：知识库
    E4 & E5 & E9 --> G1[模板库]
    E9 --> G2[案例库]
    
    %% 闭环优化
    E9 -->|驱动优化| E2
    E9 -->|驱动优化| E4
    E9 -->|驱动优化| E7
    
    %% 样式
    style A1 fill:#7c3aed,stroke:#4c1d95,color:#fff
    style B1 fill:#7c3aed,stroke:#4c1d95,color:#fff
    style C1 fill:#7c3aed,stroke:#4c1d95,color:#fff
    style C2 fill:#7c3aed,stroke:#4c1d95,color:#fff
    style C3 fill:#7c3aed,stroke:#4c1d95,color:#fff
    style D1 fill:#4f46e5,stroke:#312e81,color:#fff
    style E9 fill:#16a34a,stroke:#064e3b,color:#fff,stroke-width:4px
```

---

## 🔗 原四层文档依赖关系图谱（参考）

```mermaid
graph TD
    A[标签系统定义] --> B[工作流总览]
    A --> C[编排引擎架构]
    A --> D[Notion知识库架构]
    
    B --> E[W1 竞争对手扫描]
    B --> F[W2 潜力内容扫描]
    B --> G[W3 内容特征提取]
    B --> H[W4 潜力内容改编]
    B --> I[W5 大V内容改编]
    B --> J[W6 跨平台适配]
    B --> K[W7 发布排期]
    B --> L[W8 数据归因]
    B --> M[W9 复盘Agent]
    
    C --> N[自动化规则配置]
    D --> O[Notion Database配置]
    
    E & F & G & H & I & J & K & L --> M
    
    M -->|驱动优化| F
    M -->|驱动优化| H
    M -->|驱动优化| K
    
    style A fill:#4f46e5,stroke:#312e81,color:#fff
    style M fill:#16a34a,stroke:#064e3b,color:#fff,stroke-width:4px
```

---

## 🎯 快速跳转索引

### 按角色查找

#### 👨‍💼 运营负责人
- [系统实施路线图](03-implementation/roadmap.md) - 整体推进计划
- [W9 复盘Agent](02-workflows/w9-review-agent.md) - 每周决策核心
- [编排引擎架构](01-core/orchestration-architecture.md) - 自动化配置
- [联动同步日志](03-implementation/sync-log.md) - 变更管理

#### ✍️ 内容运营
- [W4 潜力内容改编](02-workflows/w4-potential-content-adaptation.md) - 核心生产流程
- [W2 潜力内容扫描](02-workflows/w2-potential-content-scan.md) - 每日选题来源
- [W6 跨平台适配](02-workflows/w6-cross-platform-adaptation.md) - 多平台发布
- [标题公式模板库](04-knowledge/templates/title-formulas.md) - 创作辅助

#### 📊 数据分析师
- [W8 数据归因](02-workflows/w8-cross-platform-analytics.md) - 数据追踪与分析
- [W9 复盘Agent](02-workflows/w9-review-agent.md) - 五维深度分析
- [标签系统定义](01-core/tag-system.md) - 数据维度定义
- [复盘决策历史](04-knowledge/cases/review-history.md) - 决策数据积累

#### 🔧 系统管理员
- [Notion知识库架构](01-core/notion-architecture.md) - Database配置
- [编排引擎架构](01-core/orchestration-architecture.md) - 自动化规则
- [系统运维SOP](03-implementation/operations-manual.md) - 日常运维
- [联动同步日志](03-implementation/sync-log.md) - 版本同步

---

### 按工作流查找

| 流程 | 起点文档 | 关键节点 |
|-----|---------|---------|
| **账号发现流程** | [W1 竞争对手扫描](02-workflows/w1-competitor-scan.md) → W3 特征提取 | 对标账号库 → 涨粉启动内容拆解 |
| **内容生产流程** | [W2 潜力内容扫描](02-workflows/w2-potential-content-scan.md) → W4 改编 → W6 适配 | Top10清单 → 改编 → 多平台版本 |
| **发布与复盘流程** | [W7 发布排期](02-workflows/w7-multiplatform-publishing.md) → W8 归因 → **W9 复盘** | 排期表 → 数据分析 → 优化决策 |

---

## ⚠️ 强制联动检查清单

> **每次修改任一文档时，必须检查以下对应项**

### 🔴 标签系统变更 → 需同步更新
| 变更章节 | 影响范围 | 需同步文档位置 |
|---------|---------|--------------|
| L0代码新增/变更 | W1, W2 | [W1](02-workflows/w1-competitor-scan.md) 筛选条件、[W2](02-workflows/w2-potential-content-scan.md) 监控来源 |
| L1_HUMAN_GROWTH友好度 | W4 | [W4](02-workflows/w4-potential-content-adaptation.md) 策略选择优先级 |
| L2表格⭐评级变更 | W2, W4, W6 | W2平台适配度计算、W4/W6最适合模板 |
| 实体标签JSON新增 | W3 | [W3](02-workflows/w3-content-feature-extract.md) Step6 识别词库 |
| Hook类型值变更 | W3, W4 | W3 Step2、W4提示词模板 |
| cross_post_easy值变更 | W6 | [W6](02-workflows/w6-cross-platform-adaptation.md) 判定规则 |
| 时效性标签规则变更 | W2 | W2 时效性过滤逻辑 |

### 🟠 工作流变更 → 需同步更新
| 变更工作流 | 影响范围 | 需同步文档位置 |
|----------|---------|--------------|
| W1-W9触发条件变更 | 自动化规则 | [编排引擎架构](01-core/orchestration-architecture.md) 自动化规则 |
| W1-W9输出字段变更 | Notion字段 | [Notion架构](01-core/notion-architecture.md) Database字段 |
| W4审核通过后动作 | 待办流转 | Notion架构 自动化规则2 |

### 🟡 架构变更 → 需同步更新
| 变更类型 | 影响范围 | 需同步文档 |
|---------|---------|----------|
| 自动化规则新增/修改 | 所有工作流 | 对应工作流文档的触发条件 |
| Notion字段新增/修改 | 所有输出 | 对应工作流的输出格式 |
| W9分析维度新增/修改 | 全系统 | 所有工作流的优化反馈机制 |

---

## 📋 文档一致性自检

每次系统更新后，检查以下一致性：

### 枚举值一致性
- [ ] 所有工作流中的L0代码（7种）与标签系统一致
- [ ] 所有工作流中的L1代码（16种）与标签系统一致
- [ ] 所有工作流中的L2代码（17种）与标签系统一致
- [ ] 所有工作流中的Hook类型（6种）与标签系统一致
- [ ] 实体标签JSON（9大类）在W3和标签系统中一致

### 计算公式一致性
- [ ] W2改编适配分公式在所有文档中一致
- [ ] W8粉丝质量综合评分公式在所有文档中一致

### 自动化规则一致性
- [ ] 6条Trae自动化规则在编排架构和Notion文档中一致
- [ ] W4审核通过后的3个下游动作（W6/W7/设计Brief）在所有文档中一致

### 路径一致性
- [ ] 3个模板库路径在W3和Notion文档中一致
- [ ] 所有Database名称与字段名在各文档中引用一致

---

## 🔄 版本历史

| 版本 | 日期 | 主要更新 |
|-----|------|---------|
| V2.0 | 2026-06-20 | 🔄 系统性重构：统一目录结构 + 总索引文档 + 命名规范化 + W9闭环引擎 |
| V1.0 | 2025-07 | 初始版本，包含完整的8个工作流 + 5个核心架构文档 |

---

## 💡 快速开始

**新手引导路径**：
1. 👉 先读 [系统实施路线图](03-implementation/roadmap.md) - 了解整体规划
2. 再读 [工作流总览](01-core/workflow-overview.md) - 理解9个工作流如何协同
3. 然后读 [W2 潜力内容扫描](02-workflows/w2-potential-content-scan.md) - 从今天可以开始的工作入手
4. 最后根据角色查看对应文档

**立即行动**：今天就开始阶段1的任务，手动跑通一次完整的 W2→W4→W7→W8→W9 闭环。

---

*本文档是系统的总入口。每次系统更新后，请同步更新此文件的对应链接和版本信息。*
