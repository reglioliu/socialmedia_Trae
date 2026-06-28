# W8：跨平台数据归因工作流

> 版本：V2.0
> 最后更新：2026-06-20
> 关联文档：[标签系统定义](../01-core/tag-system.md)、[编排引擎架构](../01-core/orchestration-architecture.md)、[W9 复盘Agent](w9-review-agent.md)

---

## 1. 工作流概述

### 目标
追踪同一条内容在不同平台的表现，找出最优平台策略和改编方向，为 W9 复盘Agent提供核心数据基础。

### 触发方式
| 触发时机 | 说明 | 分析深度 |
|---------|------|---------|
| 发布后 48 小时 | 首次数据归因，初步效果评估 | 基础指标 + 初步趋势判断 |
| 发布后 7 天 | 最终数据归因，完整效果评估 | 全维度指标 + 深度分析 |
| 每周日 23:00 | 全量内容周度复盘，触发 W9 复盘 | 汇总分析 + 策略建议 |

### 人机分工
| 角色 | 职责 |
|-----|------|
| AI Agent | 自动抓取各平台数据，计算指标，执行三大核心分析，生成策略建议 |
| 运营负责人 | 审核复盘结论，验证数据准确性，确认策略调整建议 |

---

## 2. 四维数据追踪指标体系

| 维度 | 指标 | 计算方式 | 用途 | 数据来源 |
|-----|------|---------|------|---------|
| **播放/阅读** | 完播率/读完率 | 完整观看人数 / 总播放人数 | 判断内容质量吸引力 | 平台后台 |
| | 平均播放时长 | 总播放时长 / 播放人数 | 内容粘性评估 | 平台后台 |
| **互动** | 互动率 | (点赞+评论+转发+收藏) / 播放 | 判断内容传播力 | 平台后台 |
| | 转粉率 | 新增粉丝 / 播放 | 判断账号价值贡献 | 平台后台 |
| **涨粉** | 粉丝净增长 | 新增粉丝 - 取关粉丝 | 长期价值评估 | 平台后台 |
| **转化** | 私域引流率 | 私域引流数 / 播放 | 判断商业价值 | 私域后台统计 |
| | 转化率 | 付费用户数 / 引流数 | 变现效率评估 | 私域后台统计 |

### 指标权重配置（用于综合评分）
```json
{
  "weight_config": {
    "completion_rate": 0.15,
    "interaction_rate": 0.25,
    "follower_conversion_rate": 0.30,
    "private_domain_rate": 0.30
  },
  "score_formula": "综合评分 = 完播率×0.15 + 互动率×0.25 + 转粉率×0.30 + 私域引流率×0.30"
}
```

---

## 3. 三大核心分析模块

### 核心分析1：L2模板 × 平台表现矩阵

**目标**：发现哪类内容模板在哪个平台表现最好，指导 W4/W5 的平台适配策略

```json
{
  "l2_platform_matrix": {
    "analysis_id": "W8_L2MATRIX_YYYYMMDD",
    "data_time_range": "YYYY-MM-DD to YYYY-MM-DD",
    "matrix_data": {
      "L2_CHECKLIST": {
        "xiaohongshu": {"score": 9.2, "sample_size": 50, "avg_interaction_rate": 0.095},
        "douyin": {"score": 6.8, "sample_size": 45, "avg_interaction_rate": 0.065},
        "bilibili": {"score": 8.5, "sample_size": 30, "avg_interaction_rate": 0.082},
        "shipinhao": {"score": 7.5, "sample_size": 25, "avg_interaction_rate": 0.072}
      },
      "L2_SECRET": {
        "xiaohongshu": {"score": 8.7, "sample_size": 40, "avg_interaction_rate": 0.088}
      }
    },
    "top_combinations": [
      {"l2": "L2_CHECKLIST", "platform": "xiaohongshu", "score": 9.2, "confidence": "high"},
      {"l2": "L2_BEFORE_AFTER", "platform": "douyin", "score": 9.5, "confidence": "high"}
    ],
    "underperforming_combinations": [
      {"l2": "L2_MYTHBUST", "platform": "shipinhao", "score": 4.2, "reason": "视频号用户更喜欢实用内容，不喜欢观点类"}
    ],
    "recommendations": [
      "下周重点发力：L2_CHECKLIST + 小红书 组合，预计提升互动率25%",
      "减少L2_MYTHBUST在视频号的尝试，建议调整为L2_BEFORE_AFTER模板"
    ]
  }
}
```

### 核心分析2：改编策略效果对比

**目标**：评估 A/B/C/D 四种改编策略的实际效果，优化 W4 的策略选择算法

```json
{
  "strategy_comparison": {
    "analysis_id": "W8_STRATEGY_YYYYMMDD",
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
        "effect_rating": "excellent",
        "learnings": "大学生群体对工具类内容接受度高，但需要更接地气的案例，避免太专业的术语"
      }
    ],
    "strategy_summary": {
      "A": {"avg_score": 8.5, "success_rate": 0.75, "total_tests": 20, "roi_multiplier": 1.8},
      "B": {"avg_score": 7.8, "success_rate": 0.65, "total_tests": 15, "roi_multiplier": 1.5},
      "C": {"avg_score": 8.9, "success_rate": 0.80, "total_tests": 10, "roi_multiplier": 2.1},
      "D": {"avg_score": 7.2, "success_rate": 0.55, "total_tests": 8, "roi_multiplier": 1.2}
    },
    "persona_performance": {
      "大学生": {"avg_score": 8.7, "best_strategy": "A", "best_l2": "L2_STEP_BY_STEP"},
      "产品经理": {"avg_score": 8.2, "best_strategy": "C", "best_l2": "L2_TOOL_CHAIN"}
    },
    "next_week_suggestion": "策略C观点对立在B站效果最佳，ROI达到2.1倍，下周增加20%尝试比例；策略D深度降维建议暂时减少使用"
  }
}
```

### 核心分析3：平台粉丝价值排名

**目标**：量化各平台粉丝的长期价值，指导 W7 的资源分配策略

```json
{
  "platform_fan_value": {
    "analysis_id": "W8_VALUE_YYYYMMDD",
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
        "recommendation": "B站粉丝质量最高，虽然涨粉慢但价值大，建议投入40%资源",
        "cost_per_fan": 2.5
      },
      {
        "platform": "xiaohongshu",
        "total_fans_growth": 1200,
        "retention_30d": 0.65,
        "dm_rate": 0.12,
        "conversion_rate": 0.05,
        "quality_score": 0.61,
        "rank": 2,
        "recommendation": "小红书涨粉快且质量尚可，获客成本低，建议投入30%资源",
        "cost_per_fan": 1.2
      },
      {
        "platform": "douyin",
        "total_fans_growth": 1500,
        "retention_30d": 0.45,
        "dm_rate": 0.08,
        "conversion_rate": 0.025,
        "quality_score": 0.42,
        "rank": 3,
        "recommendation": "抖音涨粉最快但粉丝质量较低，适合作为流量入口，建议投入20%资源",
        "cost_per_fan": 0.8
      },
      {
        "platform": "shipinhao",
        "total_fans_growth": 300,
        "retention_30d": 0.55,
        "dm_rate": 0.10,
        "conversion_rate": 0.035,
        "quality_score": 0.51,
        "rank": 4,
        "recommendation": "视频号社交传播好但增长慢，适合作为补充渠道，建议投入10%资源",
        "cost_per_fan": 1.5
      }
    ],
    "resource_allocation_suggestion": {
      "bilibili": 0.40,
      "xiaohongshu": 0.30,
      "douyin": 0.20,
      "shipinhao": 0.10
    },
    "expected_impact": "按此资源分配，预计下月整体ROI提升22%，粉丝综合质量提升15%"
  }
}
```

---

## 4. 单条内容数据追踪卡片

用于追踪单个内容在各平台的完整表现：

```json
{
  "content_tracking_card": {
    "tracking_id": "DT_YYYYMMDD_XXXX",
    "content_base_info": {
      "content_title": "内容标题",
      "w4_adapt_id": "W4_ADAPT_XXXX",
      "l0_code": "L0_AITOOL",
      "l1_code": "L1_TUTORIAL",
      "l2_primary": "L2_STEP_BY_STEP",
      "adaptation_strategy": "A"
    },
    "platform_performance": {
      "douyin": {
        "publish_datetime": "YYYY-MM-DD HH:mm:ss",
        "publish_order": 1,
        "views_48h": 25000,
        "views_7d": 45000,
        "likes_7d": 3200,
        "comments_7d": 185,
        "shares_7d": 420,
        "favorites_7d": 890,
        "new_fans_7d": 125,
        "completion_rate": 0.52,
        "interaction_rate": 0.104,
        "follower_conversion_rate": 0.0028,
        "final_score": 7.8
      }
    },
    "cross_platform_comparison": {
      "best_performing_platform": "xiaohongshu",
      "worst_performing_platform": "shipinhao",
      "performance_gap": "2.3倍",
      "key_insights": [
        "同一个Hook在小红书效果是抖音的1.8倍",
        "小红书的收藏率特别高，说明实用价值感知强"
      ]
    },
    "optimization_suggestions": [
      "该内容的Hook在小红书表现好，可复用该Hook类型到其他内容",
      "抖音版本可以尝试增加一个反转点，提升完播率"
    ]
  }
}
```

---

## 5. 每周数据复盘报告完整JSON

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
      "avg_content_score": 7.6,
      "platform_breakdown": {
        "douyin": {"views": 500000, "fans_growth": 1500, "avg_score": 6.8},
        "xiaohongshu": {"views": 380000, "fans_growth": 800, "avg_score": 8.5},
        "bilibili": {"views": 250000, "fans_growth": 400, "avg_score": 8.2},
        "shipinhao": {"views": 120000, "fans_growth": 100, "avg_score": 5.9}
      },
      "wow_vs_last_week": {
        "total_views": "+15%",
        "total_interactions": "+22%",
        "total_fans_growth": "+18%",
        "avg_content_score": "+0.3"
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
    "under_performers": [
      {
        "content_title": "本周表现不佳内容",
        "platform": "shipinhao",
        "l2_template": "L2_MYTHBUST",
        "views": 8000,
        "root_causes": ["Hook太长，前5秒没抓住用户", "内容太深度，不符合视频号用户习惯"],
        "improvement_actions": ["缩短Hook到3秒以内", "调整为更实用的L2_CHECKLIST模板"]
      }
    ],
    "strategy_adjustment_proposals": [
      {
        "proposal_id": "PROP_001",
        "category": "content_direction",
        "proposal": "重点发力 L0_HUMAN_GROWTH + L2_CHECKLIST 组合",
        "evidence": "该组合近4周平均互动率9.2%，高于均值35%",
        "expected_impact": "+25% 互动率",
        "priority": "high",
        "implementation_effort": "low",
        "status": "pending_review"
      },
      {
        "proposal_id": "PROP_002",
        "category": "platform_focus",
        "proposal": "B站投入增加到40%，小红书30%，抖音20%，视频号10%",
        "evidence": "B站粉丝综合质量分0.72排名第一，是抖音的1.7倍",
        "expected_impact": "+22% 整体ROI",
        "priority": "high",
        "implementation_effort": "medium",
        "status": "pending_review"
      }
    ],
    "issues_and_risks": [
      {
        "issue": "抖音近期限流严重，同质化内容推荐量下降",
        "severity": "medium",
        "affected_area": "douyin_content_reach",
        "countermeasure": "增加差异化程度，延长与小红书的发布间隔到4小时",
        "recovery_time_estimate": "2 weeks"
      }
    ],
    "audit_info": {
      "audit_status": "pending_review",
      "auditor": null,
      "audit_time": null,
      "management_decisions": [],
      "w9_review_triggered": false,
      "w9_review_id": null
    },
    "next_week_forecast": {
      "expected_total_views": 1400000,
      "expected_total_fans_growth": 3200,
      "key_assumptions": ["B站推荐算法保持稳定", "小红书继续扶持干货内容"],
      "risks_to_monitor": ["抖音限流加剧", "新竞争者进入"]
    }
  }
}
```

---

## 6. 人工审核节点

### 审核清单（强制4项）
- [ ] **数据完整性**：各平台数据是否完整抓取，无异常缺失，时间范围准确
- [ ] **分析合理性**：AI得出的结论是否有数据支撑，不过度解读，相关性≠因果性
- [ ] **建议可执行性**：策略调整建议是否具体可落地，有明确的预期影响和实施难度
- [ ] **洞察遗漏检查**：是否有AI遗漏的重要洞察（如平台算法变化、突发事件影响等）

### 审核后动作
| 决策 | 后续动作 |
|-----|---------|
| ✅ **通过** | 写入 Notion 复盘库 + 更新 W4/W5 策略推荐模型 + 触发 W9 复盘Agent |
| 🔄 **需补充** | 人工补充 AI 遗漏的洞察，调整策略建议后再确认 |
| ❓ **数据异常** | 标记数据异常，注明异常原因，下周重新分析，本次仅供参考 |

---

## 7. Trae自动化规则汇总（W8专项）

| 规则ID | 触发条件 | 执行动作 |
|-------|---------|---------|
| W8_RULE_001 | 内容标记为"已发布"后 + 48小时 | 自动触发 W8 第一次数据归因（基础版） |
| W8_RULE_002 | 内容标记为"已发布"后 + 7天 | 自动触发 W8 最终数据归因（完整版） |
| W8_RULE_003 | 每周日 23:00 | 汇总本周所有 W8 报告，生成周度汇总报告，触发 W9 复盘Agent |
| W8_RULE_004 | 单条内容数据偏离均值 > 50% | 立即创建异常分析待办，推送通知给运营负责人，可提前触发 W9 专项复盘 |
| W8_RULE_005 | W8 报告审核通过 | 自动更新 W4/W5 的策略推荐权重，写入 Notion 复盘数据库 |

---

## 8. 与 W9 复盘Agent的数据接口规范

### W8 → W9 数据传输格式
W8的输出直接作为 W9 的核心输入，必须包含以下字段以确保 W9 能够正常工作：

```json
{
  "w8_to_w9_data_package": {
    "package_id": "W8_W9_PKG_YYYYMMDD",
    "generated_time": "YYYY-MM-DD HH:mm:ss",
    "data_coverage": {
      "date_range": "YYYY-MM-DD to YYYY-MM-DD",
      "total_contents": 12,
      "platforms_covered": ["douyin", "xiaohongshu", "bilibili", "shipinhao"]
    },
    "core_data": {
      "overview_metrics": {},
      "l2_platform_matrix": {},
      "strategy_comparison": {},
      "platform_fan_value": {},
      "top_performers": [],
      "under_performers": [],
      "strategy_adjustment_proposals": [],
      "issues_and_risks": []
    },
    "w8_confidence_score": 0.95,
    "data_quality_notes": ["B站有2条内容数据未完全同步，已做插值处理", "抖音数据完整度100%"]
  }
}
```

---

## 9. 联动检查机制

| 检查项 | 验证内容 | 联动文档位置 | 更新动作（如变更） |
|-------|---------|-------------|------------------|
| W9复盘维度 | W9复盘Agent的复盘维度/指标是否更新 | [W9 复盘Agent](w9-review-agent.md) | 更新 W8 输出的数据字段以适配 W9 的分析需求 |
| 自动化规则 | 编排架构文档的自动化规则是否变更 | [编排引擎架构](../01-core/orchestration-architecture.md) | 更新 W8 触发条件和提醒配置 |
| 标签系统更新 | 新增/删除 L0/L1/L2 标签代码 | [标签系统定义](../01-core/tag-system.md) | 更新 W8 分析模块中的维度枚举值，确保能正确统计 |
| 平台指标变化 | 各平台数据接口返回的指标是否有变化 | 平台开发者文档 | 更新数据抓取脚本和指标计算逻辑 |

---

*文档结束 — 与 W9 复盘Agent工作流形成完整数据闭环*
