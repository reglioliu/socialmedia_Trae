# Notion 知识库结构与自动化规则配置

---

## 1. 整体架构图

```
Notion Workspace (AI + 人性成长内容运营)
├── 📊 对标账号标签库（Database）
├── 🎯 潜力内容库（Database）
├── 🔍 内容分析库（Database）
├── 📚 模板库（Page + 3个子页面）
│   ├── 标题公式库
│   ├── 开头Hook模板库
│   └── 结尾CTA模板库
├── 📅 内容发布排期（Database）
└── 📈 数据复盘库（Database）
```

---

## 2. 各Database详细字段设计

### 2.1 对标账号标签库（account_dim）

**用途**：存储W1扫描发现的对标账号，记录账号画像与商业成熟度

| 字段名 | 类型 | 说明 | 枚举值/示例 |
|-------|------|------|------------|
| 账号名称 | Title | 账号昵称 | |
| 平台 | Select | 首发平台 | 抖音/小红书/B站/视频号 |
| 粉丝数 | Number | 当前粉丝数 | 52000 |
| 头像风格 | Select | 出镜风格 | real_person/digital_human/no_face_voice/cartoon_ip |
| 简介关键词 | Multi-select | 自动提取的bio关键词 | AI工具, 效率, 成长 |
| 更新频率 | Number | 条/天 | 1.5 |
| 平均时长 | Number | 秒 | 65 |
| 主阵地平台 | Select | platform_primary | 抖音/小红书/B站/视频号 |
| L0主导分布 | JSON | L0_Dominance | `{"L0_AITOOL": 60%, "L0_HUMAN_GROWTH": 30%}` |
| L2常用模板 | JSON | L2_Arsenal | `{"L2_STEP_BY_STEP": 40%, "L2_SECRET": 30%}` |
| 标志性Hook | Text | Hook_Signature | "今天给大家揭秘一个..." |
| 常驻实体 | Multi-select | Entity_Loyalty | ChatGPT, Notion AI, n8n |
| 跨平台分布 | JSON | Platform_Dist | `{"抖音": 60%, "小红书": 30%}` |
| 商业成熟度 | Select | business_maturity | BIZ_SEED/BIZ_VALIDATED/BIZ_SCALING/BIZ_MATURITY |
| 核心变现模式 | Select | core_biz_model | MODEL_EDU/MODEL_TOOL/MODEL_SERVICE/MODEL_IP/MODEL_ECOM |
| 涨粉启动内容ID | Relation | 关联到内容分析库 | |
| 加入日期 | Date | W1发现日期 | 2025-01-15 |
| 审核状态 | Select | 人工审核状态 | 待审核/通过/待定/拒绝 |
| 备注 | Text | | |

**自动化规则**：
- 当"审核状态"变为"通过"时，自动触发：该账号近30条内容执行W3特征提取

---

### 2.2 潜力内容库（video_fact 轻量版）

**用途**：存储W2扫描发现的潜力内容，等待W4改编

| 字段名 | 类型 | 说明 | 枚举值 |
|-------|------|------|--------|
| 内容标题 | Title | | |
| 内容URL | URL | | |
| 来源账号 | Relation | 关联对标账号标签库 | |
| 发布平台 | Select | | 抖音/小红书/B站/视频号 |
| 发布时间 | Date | | |
| L0 | Select | l0_code | L0_AITOOL/L0_PDV_SYS/L0_CAREER/L0_MINDSET/L0_IDENTITY/L0_NEWS/L0_HUMAN_GROWTH |
| L1 | Select | l1_code | L1_DEMO/L1_TUTORIAL/L1_WORKFLOW/.../L1_SELF_AWARENESS/... |
| L2 | Select | l2_primary | L2_BEFORE_AFTER/L2_SECRET/L2_STEP_BY_STEP/...（共17种） |
| Hook类型 | Select | hook_type | result_first/question/statement/controversy/fear/curiosity |
| 改编适配分 | Number | W2计算得分 | 8.7 |
| 平台适配度 | Number | | 5 |
| 定位匹配度 | Number | | 9 |
| 改编难度 | Number | 1-10 | 3 |
| 改编角度建议 | Multi-select | 自动生成 | 人群置换, 场景置换, 观点对立 |
| trend_lifecycle | Select | 趋势生命周期 | rising/peak/fading/evergreen |
| tool_deprecation_risk | Select | 工具过时风险 | low/medium/high |
| 播放量 | Number | | 150000 |
| 点赞数 | Number | | 8500 |
| 收藏点赞比 | Number | save_like_ratio | 0.53 |
| 审核状态 | Select | | 待选择/已选中改编/暂不改编 |
| 关联W4任务 | Relation | 关联到任务管理 | |
| 入选日期 | Date | W2发现日期 | |

**自动化规则**：
- 当"审核状态"变为"已选中改编"时，自动创建W4改编任务

---

### 2.3 内容分析库（video_fact 完整版）

**用途**：存储W3完整拆解结果，作为所有工作流的核心数据层

| 字段名 | 类型 | 说明 |
|-------|------|------|
| 内容ID | Title | raw_video_id |
| 内容URL | URL | |
| 平台 | Select | |
| raw_video_id | Text | 平台原始ID |
| 账号ID | Relation | 关联对标账号标签库 |

#### 核心标签

| 字段名 | 类型 | 枚举值 |
|-------|------|--------|
| l0_code | Select | 7种L0 |
| l1_code | Select | 16种L1 |
| l2_primary | Select | 17种L2 |
| l2_secondary | Select | 17种L2 |
| hook_type | Select | 6种Hook类型 |
| formats | Multi-select | face_talk/screen_record/vlog/slides/...（8种） |

#### 实体标签

| 字段名 | 类型 |
|-------|------|
| llm_models | Multi-select |
| image_tools | Multi-select |
| video_tools | Multi-select |
| office_ai | Multi-select |
| automation | Multi-select |
| overseas_tools | Multi-select |
| concepts | Multi-select |
| persona_cn | Multi-select |
| persona_overseas | Multi-select |

#### 平台适配标签（V2新增）

| 字段名 | 类型 | 枚举值 |
|-------|------|--------|
| platform_origin | Select | douyin/xiaohongshu/bilibili/shipinhao |
| cross_post_easy | Select | low/medium/high |
| format_adapt_need | Select | none/add_subtitle/change_cover/rerecord_hook/full_remake |

#### 时效性标签（V2新增）

| 字段名 | 类型 | 枚举值 |
|-------|------|--------|
| trend_lifecycle | Select | rising/peak/fading/evergreen |
| tool_deprecation_risk | Select | low/medium/high |
| seasonal_fit | Select | none/back_to_school/year_end/tax_season/spring_festival |
| content_expire_date | Date | |

#### 变现标签

| 字段名 | 类型 | 枚举值 |
|-------|------|--------|
| monetization_frontend | Multi-select | M_FREE_RES/M_LOW_TICKET/M_GUIDE_PRIVATE/...（6种） |
| monetization_backend | Select | B_DIGITAL_PROD/B_ONLINE_COURSE/...（6种） |

#### 数据指标

| 字段名 | 类型 |
|-------|------|
| view_count | Number |
| like_count | Number |
| comment_count | Number |
| share_count | Number |
| save_count | Number |
| save_like_ratio | Number |
| comment_sentiment | Select |
| snapshot_time | Date |

#### 内容拆解详情

| 字段名 | 类型 |
|-------|------|
| 标题分析 | Page | 嵌入W3拆解卡片的标题部分 |
| 开头Hook | Page | 嵌入开头分析部分 |
| 正文结构 | Page | 嵌入正文结构部分 |
| 结尾CTA | Page | 嵌入结尾分析部分 |
| 评论区洞察 | Page | 嵌入评论区洞察部分 |
| 拆解卡片链接 | URL | 链接到完整的拆解文档 |
| 拆解完成时间 | Date | |
| 人工审核状态 | Select | 待审核/已审核/需修正 |

---

### 2.4 模板库（Page）

**结构**：
```
模板库（主Page）
├── 📝 标题公式库（子Page）
│   └── 表格：公式名称、结构示例、适用L0、平均播放、使用示例
├── 🎣 开头Hook模板库（子Page）
│   └── 按Hook类型分类的代码块（result_first/question/...）
└── 🎬 结尾CTA模板库（子Page）
    └── 按行动指令类型分类的代码块
```

**更新机制**：
- W3每完成10条内容拆解，自动执行模板库去重更新
- 每周日凌晨自动执行全库去重+统计更新

---

### 2.5 内容发布排期（Database）

**用途**：W7生成的多平台发布计划

| 字段名 | 类型 | 说明 |
|-------|------|------|
| 内容标题 | Title | |
| 目标平台 | Select | 抖音/小红书/B站/视频号 |
| 排期时间 | Date + Time | |
| 内容稿链接 | URL | |
| 封面图 | Files & media | |
| 话题标签 | Text | |
| 发布状态 | Select | 待发布/已发布/已延期 |
| 负责人 | Person | |
| 数据追踪ID | Text | 用于W8关联 |
| 关联W6任务 | Relation | |
| 备注 | Text | |

**自动化规则**：
- 到达排期时间前30分钟 → 创建"发布前检查"待办 + 推送通知
- 发布状态变为"已发布"后 → 48小时和7天后触发W8数据归因

---

### 2.6 数据复盘库（Database）

**用途**：存储W8生成的每周复盘报告与洞察

| 字段名 | 类型 | 说明 |
|-------|------|------|
| 周报标题 | Title | 第X周数据复盘报告 |
| 周次 | Number | |
| 开始日期 | Date | |
| 结束日期 | Date | |

#### 核心数据汇总

| 字段名 | 类型 | 说明 |
|-------|------|------|
| 本周发布内容数 | Number | |
| 总播放量 | Number | |
| 总互动量 | Number | |
| 总涨粉 | Number | |
| 各平台数据 | JSON | `{"抖音": {"播放": 50万, "涨粉": 2000}, ...}` |

#### 三大分析结论

| 字段名 | 类型 |
|-------|------|
| L2平台表现矩阵 | File（嵌入图片/表格） |
| 改编策略效果对比 | File（嵌入图片/表格） |
| 平台粉丝价值排名 | File（嵌入图片/表格） |

#### 策略调整与执行

| 字段名 | 类型 | 说明 |
|-------|------|------|
| 下周策略建议 | Text | |
| 策略调整项 | Multi-select | 内容方向/平台侧重/改编策略/发布时间 |
| 优先级 | Select | 高/中/低 |
| 负责人 | Person | |
| 审核状态 | Select | 待审核/已确认/已执行 |
| 完整报告链接 | URL | 链接到详细Markdown报告 |
| 生成时间 | Date | |

---

## 3. Trae 自动化规则配置（5条核心规则）

### 规则1：每日潜力内容扫描

```
规则名称：W2每日自动扫描
Trigger: Cron 定时触发 → 每日 09:00
Action:
  1. 调用AI Agent执行W2工作流
  2. 将Top10结果写入"潜力内容库"Database
  3. 创建待办"审核今日潜力内容Top10"→ 分配给运营负责人
  4. Trae内置通知推送
```

### 规则2：待办状态变更驱动下游任务

```
规则名称：W4审核通过 → 自动创建下游任务
Trigger: 待办状态变更 = "审核通过"
Condition: 待办标题包含 "内容草稿审核" AND 关联W4任务
Action:
  1. 自动创建W6跨平台适配任务 → 分配给内容运营
  2. 自动创建W7发布排期任务 → 分配给内容运营
  3. 自动创建设计Brief待办 → 分配给设计师
  4. 更新"潜力内容库"状态 = "改编中"
```

### 规则3：发布时间自动提醒

```
规则名称：W7发布前30分钟提醒
Trigger: 到达"内容发布排期"中的排期时间前 30 分钟
Action:
  1. 创建待办"[平台]发布前检查"→ 分配给对应负责人
  2. 附带：内容稿链接 + 封面图 + 6项检查清单
  3. Trae内置通知 + 邮件/企业微信通知
```

### 规则4：发布后数据自动追踪（48小时）

```
规则名称：W8发布后48小时首次归因
Trigger: 内容发布时间 + 48小时（由W7标记发布时间后计算）
Action:
  1. 调用AI Agent执行W8数据归因工作流（第一次）
  2. 抓取各平台数据
  3. 计算4维度指标
  4. 生成初步分析结论
  5. 创建待办"审核首次数据复盘"→ 分配给运营负责人
```

### 规则5：发布后数据自动追踪（7天）

```
规则名称：W8发布后7天最终归因
Trigger: 内容发布时间 + 7天
Action:
  1. 调用AI Agent执行W8数据归因工作流（最终版）
  2. 更新所有平台数据
  3. 执行三大核心分析
  4. 生成完整周报，写入"数据复盘库"Database
  5. 创建待办"审核本周数据复盘"→ 分配给运营负责人
  6. 更新W4/W5改编策略推荐模型
```

---

## 4. 任务状态流转图

```
W2发现潜力内容
    ↓
创建W4改编任务 → [草稿生成中] → [待审核] → ✅审核通过
                                                        ↓
                        ┌──────────────────┬──────────────────┐
                        ↓                  ↓                  ↓
                创建W6适配任务      创建W7排期任务      创建设计Brief
                        ↓                  ↓                  ↓
                   [适配中]            [排期生成中]         [设计中]
                        ↓                  ↓                  ↓
                   [待审核]         生成排期表→[待发布]    [交付中]
                        ↓                  ↓
                ✅审核通过          发布前30分钟提醒
                        ↓                  ↓
                进入W7排期          发布→✅已发布
                                           ↓
                                  ┌──────────────────┐
                                  ↓                  ↓
                          48小时首次归因      7天最终归因
                                  ↓                  ↓
                            [待审核]           生成完整周报
                                  ↓                  ↓
                              ✅审核通过         更新策略模型
```

---

## 5. 数据联动与同步机制

### 5.1 标签体系文档 ↔ Notion字段 同步

```
触发条件：ai-human-growth-tag-system-v2.md 有更新
执行动作：
  1. 检查所有Database的Select/Multi-select选项是否匹配
  2. 如有新增枚举值，自动添加到对应Database字段
  3. 如有删除枚举值，标记使用该值的条目为"需人工审核"
  4. 生成同步报告，创建待办"审核标签体系同步结果"
```

### 5.2 工作流文档 ↔ 自动化规则 同步

```
触发条件：任一Wx工作流文档的触发条件/输出字段有更新
执行动作：
  1. 检查对应Trae自动化规则是否需要更新
  2. 如有字段变更，更新规则中的条件判断和Action
  3. 生成变更日志，通知运营负责人规则已更新
```

---

## 6. 权限配置建议

| 角色 | 权限范围 |
|-----|---------|
| 运营负责人 | 所有Database的编辑权限 + 自动化规则管理 |
| 内容运营 | 潜力内容库/内容分析库/发布排期的编辑权限 |
| 设计师 | 发布排期的编辑权限 + 其他库只读 |
| 数据分析师 | 数据复盘库的编辑权限 + 其他库只读 |
| 外部顾问 | 所有库的只读权限 |

---

## 7. 初始化检查清单

首次部署Notion架构时需完成：

- [ ] 创建6个Database（按上述字段设计）
- [ ] 配置5条Trae自动化规则
- [ ] 导入初始对标账号（至少20个）
- [ ] 导入历史内容数据（如有）
- [ ] 配置权限（按上述角色）
- [ ] 测试W2自动化触发（手动触发一次）
- [ ] 测试完整工作流链路（W2→W4→W6→W7→W8）
- [ ] 创建模板库的3个子页面并导入初始模板

---

> **注意**：请确保所有字段名、枚举值、路径严格与四个文档规范一致。
