# W7/W8：发布排期与数据归因工作流

> 版本：V1.1
> 最后更新：2025-07
> 关联文档：`ai-human-growth-tag-system-v2.md`、`ai-human-growth-orchestration-architecture.md`、`W6-Cross-Platform-Adaptation.md`、`W9-Review-Agent.md`

---

## W7：多平台发布排期工作流

### 1. 工作流概述

#### 目标
合理安排多平台发布节奏，避免被算法判定为搬运，最大化各平台推荐效果。

#### 触发方式
W6跨平台适配定稿并审核通过后自动触发。

#### 人机分工
| 角色 | 职责 |
|-----|------|
| AI Agent | 自动生成排期表，计算各平台最佳发布时间，确保时间间隔合规 |
| 运营人员 | 发布前最后检查，执行实际发布操作 |

---

### 2. 各平台最佳发布时间表

| 平台 | 黄金时间段1 | 黄金时间段2 | 说明 |
|-----|------------|------------|------|
| **小红书** | 09:00-11:00 | 19:00-21:00 | 早高峰通勤 + 睡前刷手机 |
| **抖音** | 11:00-13:00 | 18:00-20:00 | 午休 + 晚高峰通勤 |
| **B站** | 09:00-11:00 | 14:00-16:00 | 学生课间 + 上班族下午茶时间 |
| **视频号** | - | 20:00-22:00 | 社交传播黄金时间 |

---

### 3. 多平台发布顺序算法

#### 时间间隔原则（避免搬运判定）

```
同一内容跨平台发布最小时间间隔 = 2小时
首发平台标注"原创"
其他平台可标注"已在XX首发"
差异化程度越高，间隔可适当缩短
```

#### 推荐发布顺序

| 发布顺序 | 平台 | 时间节点 | 策略说明 |
|---------|------|---------|---------|
| 第1站 | 抖音首发 | 当日 11:00-13:00 | 算法反馈最快，2小时内可判断内容质量 |
| 第2站 | 小红书 | 当日 13:00-15:00 | 根据抖音数据反馈微调标题/封面 |
| 第3站 | B站 | 当日 15:00-17:00 | 可发更长版本，补充技术细节 |
| 第4站 | 视频号 | 次日 20:00-22:00 | 根据前三平台数据做最终调整，利用社交传播 |

---

### 4. 发布前检查清单（强制6项）

| 检查项 | 检查标准 | 责任人 |
|-------|---------|-------|
| ✅ 禁忌词检查 | 标题和正文无平台禁忌词 | AI自动 + 人工复核 |
| ✅ 封面尺寸 | 符合目标平台比例要求 | 人工确认 |
| ✅ 话题标签 | 数量和质量符合平台习惯 | AI自动 + 人工复核 |
| ✅ 行动指令 | CTA适配目标平台用户习惯 | AI自动 + 人工复核 |
| ✅ 时间间隔 | 跨平台发布时间间隔 ≥ 2小时 | 系统自动校验 |
| ✅ 账号状态 | 各平台账号正常，无违规限流 | 人工确认 |

---

### 5. 发布排期表JSON格式

```json
{
  "schedule_metadata": {
    "schedule_id": "W7_SCHED_YYYYMMDD_XXXX",
    "source_content_id": "W6_ADAPT_XXXX",
    "content_series": "AI工具效率系列",
    "generate_time": "YYYY-MM-DD HH:mm:ss",
    "total_platforms": 4
  },
  "platform_schedules": [
    {
      "platform": "douyin",
      "publish_order": 1,
      "scheduled_datetime": "YYYY-MM-DD 11:30:00",
      "content_title": "抖音版本标题",
      "content_draft_url": "https://xxx.com/draft1",
      "cover_image_url": "https://xxx.com/cover1.jpg",
      "hashtags": "#AI工具 #效率提升 #ChatGPT",
      "status": "scheduled|published|delayed",
      "assigned_to": "运营A",
      "data_tracking_id": "DT_DOUYIN_XXXX",
      "pre_check_completed": true,
      "pre_check_items": {
        "forbidden_words": "passed",
        "cover_size": "passed",
        "hashtags_count": "passed",
        "cta_fit": "passed",
        "time_interval": "passed",
        "account_status": "passed"
      }
    },
    {
      "platform": "xiaohongshu",
      "publish_order": 2,
      "scheduled_datetime": "YYYY-MM-DD 13:30:00",
      "time_interval_from_previous_hours": 2,
      "status": "scheduled"
    }
  ],
  "today_reminders": [
    {
      "platform": "douyin",
      "reminder_time": "YYYY-MM-DD 11:00:00",
      "task_description": "抖音发布前30分钟检查"
    }
  ],
  "notes": "注意观察抖音首发2小时数据，根据点赞率调整小红书标题"
}
```

---

## W8：跨平台数据归因工作流

### 1. 工作流概述

#### 目标
追踪同一条内容在不同平台的表现，找出最优平台策略和改编方向，为W9复盘Agent提供数据基础。

#### 触发方式
| 触发时机 | 说明 |
|---------|------|
| 发布后48小时 | 首次数据归因，初步效果评估 |
| 发布后7天 | 最终数据归因，完整效果评估 |
| 每周日凌晨 | 全量内容周度复盘，触发W9复盘Agent |

#### 人机分工
| 角色 | 职责 |
|-----|------|
| AI Agent | 自动抓取各平台数据，计算指标，执行三大核心分析 |
| 运营负责人 | 审核复盘结论，确认策略调整建议 |

---

### 2. 四维数据追踪指标体系

| 维度 | 指标 | 计算方式 | 用途 |
|-----|------|---------|------|
| **播放/阅读** | 完播率/读完率 | 完整观看人数 / 总播放人数 | 判断内容质量吸引力 |
| | 平均播放时长 | 总播放时长 / 播放人数 | 内容粘性评估 |
| **互动** | 互动率 | (点赞+评论+转发+收藏) / 播放 | 判断内容传播力 |
| | 转粉率 | 新增粉丝 / 播放 | 判断账号价值贡献 |
| **涨粉** | 粉丝净增长 | 新增粉丝 - 取关粉丝 | 长期价值评估 |
| **转化** | 私域引流率 | 私域引流数 / 播放 | 判断商业价值 |
| | 转化率 | 付费用户数 / 引流数 | 变现效率评估 |

---

### 3. 三大核心分析模块

#### 核心分析1：L2模板 × 平台表现矩阵

**目标**：发现哪类内容模板在哪个平台表现最好

```json
{
  "l2_platform_matrix": {
    "matrix_data": {
      "L2_CHECKLIST": {
        "xiaohongshu": {"score": 9.2, "sample_size": 50},
        "douyin": {"score": 6.8, "sample_size": 45},
        "bilibili": {"score": 8.5, "sample_size": 30},
        "shipinhao": {"score": 7.5, "sample_size": 25}
      },
      "L2_SECRET": {
        "xiaohongshu": {"score": 8.7, "sample_size": 40}
      }
    },
    "top_combinations": [
      {"l2": "L2_CHECKLIST", "platform": "xiaohongshu", "score": 9.2},
      {"l2": "L2_BEFORE_AFTER", "platform": "douyin", "score": 9.5}
    ],
    "recommendations": [
      "下周重点发力：L2_CHECKLIST + 小红书 组合",
      "减少L2_MYTHBUST在视频号的尝试"
    ]
  }
}
```

#### 核心分析2：改编策略效果对比

**目标**：评估A/B/C/D四种改编策略的实际效果

```json
{
  "strategy_comparison": {
    "comparison_data": [
      {
        "source_content_id": "VID_001",
        "strategy_code": "A",
        "strategy_name": "人群置换",
        "target_platform": "xiaohongshu",
        "target_persona": "大学生",
        "view_count": 120000,
        "interaction_rate": 0.085,
        "follower_growth_rate": 0.012,
        "effect_rating": "excellent|good|average|poor",
        "learnings": "大学生群体对工具类内容接受度高，但需要更接地气的案例"
      }
    ],
    "strategy_summary": {
      "A": {"avg_score": 8.5, "success_rate": 0.75, "total_tests": 20},
      "B": {"avg_score": 7.8, "success_rate": 0.65, "total_tests": 15},
      "C": {"avg_score": 8.9, "success_rate": 0.80, "total_tests": 10},
      "D": {"avg_score": 7.2, "success_rate": 0.55, "total_tests": 8}
    },
    "next_week_suggestion": "策略C观点对立在B站效果最佳，下周增加20%尝试比例"
  }
}
```

#### 核心分析3：平台粉丝价值排名

**目标**：量化各平台粉丝的长期价值，指导资源分配

```json
{
  "platform_fan_value": {
    "value_formula": "粉丝质量综合评分 = 30天留存率 × 0.4 + 私信率 × 0.3 + 转化率 × 0.3",
    "ranking_data": [
      {
        "platform": "bilibili",
        "total_fans_growth": 500,
        "retention_30d": 0.78,
        "dm_rate": 0.15,
        "conversion_rate": 0.08,
        "quality_score": 0.72,
        "rank": 1,
        "recommendation": "B站粉丝质量最高，虽然涨粉慢但价值大，建议投入40%资源"
      },
      {
        "platform": "xiaohongshu",
        "total_fans_growth": 1200,
        "retention_30d": 0.65,
        "dm_rate": 0.12,
        "conversion_rate": 0.05,
        "quality_score": 0.61,
        "rank": 2,
        "recommendation": "小红书涨粉快且质量尚可，建议投入30%资源"
      }
    ],
    "resource_allocation_suggestion": {
      "bilibili": 0.40,
      "xiaohongshu": 0.30,
      "douyin": 0.20,
      "shipinhao": 0.10
    }
  }
}
```

---

### 4. 每周数据复盘报告完整JSON

```json
{
  "weekly_report": {
    "report_id": "W8_REPORT_YYYYMMDD",
    "week_number": 28,
    "date_range": {
      "start": "YYYY-MM-DD",
      "end": "YYYY-MM-DD"
    },
    "overview_metrics": {
      "total_contents_published": 12,
      "total_views": 1250000,
      "total_interactions": 85000,
      "total_fans_growth": 2800,
      "platform_breakdown": {
        "douyin": {"views": 500000, "fans_growth": 1500},
        "xiaohongshu": {"views": 380000, "fans_growth": 800},
        "bilibili": {"views": 250000, "fans_growth": 400},
        "shipinhao": {"views": 120000, "fans_growth": 100}
      }
    },
    "l2_platform_matrix": {},
    "strategy_comparison": {},
    "platform_fan_value": {},
    "top_performers": [
      {
        "content_title": "本周爆款标题",
        "platform": "bilibili",
        "l2_template": "L2_STEP_BY_STEP",
        "views": 125000,
        "success_factors": ["开头Hook精准", "步骤清晰", "评论区互动好"],
        "replicable_experience": ["前3秒抛出数据冲击", "每10秒一个知识点", "结尾主动提问引导评论"]
      }
    ],
    "strategy_adjustment_proposals": [
      {
        "proposal_id": "PROP_001",
        "category": "content_direction",
        "proposal": "重点发力 L0_HUMAN_GROWTH + L2_CHECKLIST 组合",
        "evidence": "该组合近4周平均互动率9.2%，高于均值35%",
        "priority": "high|medium|low",
        "status": "pending_review"
      },
      {
        "proposal_id": "PROP_002",
        "category": "platform_focus",
        "proposal": "B站投入增加到40%，小红书30%，抖音20%，视频号10%",
        "evidence": "B站粉丝综合质量分0.72排名第一，是抖音的1.7倍",
        "priority": "high",
        "status": "pending_review"
      }
    ],
    "issues_and_risks": [
      {
        "issue": "抖音近期限流严重，同质化内容推荐量下降",
        "severity": "medium",
        "countermeasure": "增加差异化程度，延长与小红书的发布间隔到4小时"
      }
    ],
    "audit_info": {
      "audit_status": "pending_review|approved|adjusted",
      "auditor": null,
      "audit_time": null,
      "management_decisions": [],
      "w9_review_triggered": false
    }
  }
}
```

---

### 5. 人工审核节点

#### 审核清单（强制4项）
- [ ] **数据完整性**：各平台数据是否完整抓取，无异常缺失
- [ ] **分析合理性**：AI得出的结论是否有数据支撑，不过度解读
- [ ] **建议可执行性**：策略调整建议是否具体可落地
- [ ] **洞察遗漏检查**：是否有AI遗漏的重要洞察

#### 审核后动作
| 决策 | 后续动作 |
|-----|---------|
| ✅ **通过** | 写入Notion复盘库 + 更新W4/W5策略推荐模型 + 触发W9复盘Agent |
| 🔄 **需补充** | 人工补充AI遗漏的洞察后再确认 |
| ❓ **数据异常** | 标记数据异常，下周重新分析 |

---

## Trae自动化规则汇总（W7/W8）

| 规则ID | 触发条件 | 执行动作 |
|-------|---------|---------|
| RULE_001 | W4/W5待办状态="审核通过" | 自动创建W6+W7+设计Brief任务 |
| RULE_002 | W6待办状态="已适配" | 自动触发W7排期计算 |
| RULE_003 | 到达排期时间前30分钟 | 创建"[平台]发布前检查"待办 + 推送通知 |
| RULE_004 | 标记为"已发布"后 + 48小时 | 自动触发W8第一次数据归因 |
| RULE_005 | 标记为"已发布"后 + 7天 | 自动触发W8最终数据归因 |
| RULE_006 | 每周日 23:00 | 汇总本周W8报告，触发W9复盘Agent |

---

## 联动检查机制

| 检查项 | 验证内容 | 联动文档位置 | 更新动作（如变更） |
|-------|---------|-------------|------------------|
| 最佳发布时间 | 编排架构文档的各平台最佳发布时间是否变更 | 编排架构文档 | 更新W7工作流最佳时间段配置 |
| 自动化规则 | 编排架构文档的自动化规则是否变更 | 编排架构文档 | 更新W7提醒配置和W8触发条件 |
| W9复盘规则 | W9复盘Agent的复盘维度/指标是否更新 | W9-Review-Agent.md | 更新W8输出的数据字段以适配 |

---

*文档结束 — 与W9复盘Agent工作流形成闭环*
