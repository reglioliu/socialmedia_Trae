# W9：复盘Agent工作流

> 版本：V1.0
> 创建日期：2025-07
> 核心定位：全流程质量与效率提升引擎
> 关联文档：W1-W8所有工作流、`ai-human-growth-tag-system-v2.md`、`ai-human-growth-orchestration-architecture.md`

---

## 1. 复盘Agent概述

### 🎯 核心使命
对整个内容生产流水线（W1→W8）进行持续的质量监控、效率分析和优化建议，与用户协同决策，形成数据驱动的迭代闭环。

### 🚀 触发时机

| 触发类型 | 时机 | 复盘深度 |
|---------|------|---------|
| 🔄 周度常规复盘 | 每周一 09:00 | 全量深度复盘 |
| 📊 项目里程碑复盘 | 每完成10条内容发布 | 效率+质量双维度 |
| ⚠️ 异常触发复盘 | 连续3条内容表现不及预期 | 问题专项诊断 |
| 👤 手动触发 | 用户随时发起 | 自定义维度 |

### 🤝 人机协同模式

| 角色 | 职责 |
|-----|------|
| **复盘Agent（AI）** | 数据收集、多维度分析、问题诊断、优化建议生成、决策预案准备 |
| **用户/运营负责人** | 审核复盘结论、确认优化建议、决策迭代优先级、提供业务视角输入 |

---

## 2. 复盘分析五维模型

### 📐 维度1：质量维度分析

#### 分析指标体系

```json
{
  "quality_analysis": {
    "content_quality_metrics": {
      "avg_interaction_rate": {
        "value": 0.072,
        "target": 0.080,
        "trend": "rising|stable|falling",
        "vs_last_week": "+5.2%"
      },
      "avg_completion_rate": {
        "value": 0.65,
        "target": 0.70,
        "trend": "stable",
        "vs_last_week": "-1.2%"
      },
      "avg_follower_conversion": {
        "value": 0.012,
        "target": 0.015,
        "trend": "rising",
        "vs_last_week": "+12.5%"
      }
    },
    "quality_breakdown_by_l2": {
      "L2_CHECKLIST": {"interaction_rate": 0.092, "sample_size": 15},
      "L2_BEFORE_AFTER": {"interaction_rate": 0.095, "sample_size": 12},
      "L2_STEP_BY_STEP": {"interaction_rate": 0.088, "sample_size": 10}
    },
    "quality_issues": [
      {
        "issue_type": "hook_quality",
        "description": "前3秒Hook冲击力不足",
        "affected_contents": 8,
        "severity": "high|medium|low",
        "evidence": "含数字冲击的Hook完播率比平均值高28%"
      }
    ]
  }
}
```

#### 质量诊断框架

| 诊断项 | 优秀标准 | 预警阈值 | 改进方向 |
|-------|---------|---------|---------|
| Hook质量 | 前3秒跳出率 < 35% | 前3秒跳出率 > 50% | 优化开头话术，增加数字/情绪冲击 |
| 信息密度 | 每10秒≥2个知识点 | 每10秒<1个知识点 | 增加干货密度，压缩废话 |
| 结尾转化 | CTA点击率 > 5% | CTA点击率 < 2% | 强化行动指令，降低行动门槛 |
| 标签准确率 | 人工审核一致率 > 90% | 人工审核一致率 < 75% | 更新标签识别规则，增加训练样本 |

---

### ⏱️ 维度2：效率维度分析

#### 流水线效率看板

```json
{
  "efficiency_analysis": {
    "pipeline_cycle_time": {
      "total_avg_hours": 24.5,
      "target_hours": 18,
      "breakdown_by_stage": {
        "W1_scan": {"avg_hours": 2, "bottleneck": false},
        "W2_screening": {"avg_hours": 1.5, "bottleneck": false},
        "W3_extract": {"avg_hours": 3, "bottleneck": false},
        "W4_adaptation": {"avg_hours": 6, "bottleneck": true},
        "W6_cross_platform": {"avg_hours": 4, "bottleneck": false},
        "W7_scheduling": {"avg_hours": 1, "bottleneck": false},
        "human_audit_queue": {"avg_hours": 7, "bottleneck": true}
      }
    },
    "bottleneck_analysis": [
      {
        "stage": "W4内容改编",
        "wait_time_hours": 6,
        "root_cause": "AI生成后人工修改比例高达45%",
        "suggested_fix": "优化W4提示词模板，增加高质量样例Few-shot"
      },
      {
        "stage": "人工审核队列",
        "wait_time_hours": 7,
        "root_cause": "审核人员只有1人，高峰期积压",
        "suggested_fix": "增加AI预审机制，过滤80%无问题内容"
      }
    ],
    "automation_rate": {
      "current": 0.65,
      "target": 0.80,
      "improvement_potential": [
        "W6跨平台适配可自动化率从40%提升至70%",
        "审核环节引入AI预审，减少人工审核量"
      ]
    }
  }
}
```

#### 效率优化杠杆

| 优化杠杆 | 当前状态 | 提升潜力 | 实施难度 | ROI预估 |
|---------|---------|---------|---------|--------|
| AI预审机制 | 未启用 | 减少50%审核时间 | ★★ | 极高 |
| W4提示词优化 | V1版本 | 减少30%人工修改 | ★ | 高 |
| 模板库自动更新 | 半自动 | 减少20%重复工作 | ★★ | 中 |
| 跨平台适配自动化 | 半手动 | 减少60%适配时间 | ★★★ | 中高 |

---

### 🏷️ 维度3：标签体系有效性分析

#### 标签诊断与迭代建议

```json
{
  "tag_system_analysis": {
    "l0_analysis": {
      "distribution": {
        "L0_AITOOL": 0.45,
        "L0_HUMAN_GROWTH": 0.30,
        "L0_MINDSET": 0.15,
        "L0_CAREER": 0.10
      },
      "performance_gap": {
        "best_performing": "L0_HUMAN_GROWTH",
        "worst_performing": "L0_MINDSET",
        "recommendation": "增加L0_HUMAN_GROWTH内容比例到40%"
      }
    },
    "l2_template_analysis": {
      "top_performers": [
        {"template": "L2_CHECKLIST", "avg_score": 9.2, "platform": "小红书"},
        {"template": "L2_BEFORE_AFTER", "avg_score": 9.5, "platform": "抖音"}
      ],
      "underperformers": [
        {"template": "L2_HOT_TAKE", "avg_score": 5.8, "reason": "观点不够极端，缺乏争议性"}
      ]
    },
    "tag_iteration_proposals": [
      {
        "proposal_type": "new_tag",
        "tag_name": "L2_TOOL_REVIEW",
        "rationale": "工具测评类内容近期数据表现突出，已有8条验证，平均互动率11%",
        "estimated_impact": "+8%整体互动率"
      },
      {
        "proposal_type": "deprecate_tag",
        "tag_name": "L2_POETIC",
        "rationale": "历史仅3条使用，平均互动率3.2%远低于均值",
        "estimated_impact": "减少无效标签，提升分类准确率"
      }
    ]
  }
}
```

---

### 👥 维度4：团队协作分析

#### 角色效能与协作瓶颈

```json
{
  "team_analysis": {
    "role_efficiency": {
      "content_operator": {
        "avg_daily_output": 2.5,
        "target": 3,
        "time_allocation": {
          "content_creation": 0.40,
          "review_audit": 0.35,
          "admin_tasks": 0.25
        }
      },
      "designer": {
        "avg_daily_covers": 4,
        "target": 6,
        "wait_time_days": 1.2
      }
    },
    "handover_analysis": {
      "W4→W6_handover": {"avg_delay_hours": 3, "issue": "交接文档不完整"},
      "W6→Design_handover": {"avg_delay_hours": 5, "issue": "设计需求描述模糊"}
    },
    "collaboration_improvements": [
      {
        "area": "交接标准化",
        "problem": "W4到W6交接经常缺少关键信息",
        "solution": "创建标准交接Checklist模板，强制字段校验",
        "expected_saving": "2小时/每条内容"
      }
    ]
  }
}
```

---

### 📈 维度5：ROI与资源分配分析

#### 资源投入产出评估

```json
{
  "roi_analysis": {
    "platform_roi": {
      "bilibili": {
        "resource_input_percent": 0.25,
        "output_contribution_percent": 0.45,
        "roi_ratio": 1.8,
        "recommendation": "增加投入至35%"
      },
      "xiaohongshu": {
        "resource_input_percent": 0.30,
        "output_contribution_percent": 0.35,
        "roi_ratio": 1.17,
        "recommendation": "维持现有投入"
      },
      "douyin": {
        "resource_input_percent": 0.35,
        "output_contribution_percent": 0.15,
        "roi_ratio": 0.43,
        "recommendation": "优化投入结构，减少至25%"
      }
    },
    "content_type_roi": {
      "tool_tutorial": {"roi": 2.1, "suggestion": "重点投入"},
      "mindset_sharing": {"roi": 1.5, "suggestion": "维持"},
      "industry_commentary": {"roi": 0.8, "suggestion": "减少尝试"}
    },
    "resource_reallocation_proposal": {
      "from": ["douyin_general_content", "industry_commentary"],
      "to": ["bilibili_deep_dive", "xiaohongshu_checklist"],
      "expected_impact": "+25%整体ROI，预计4周见效"
    }
  }
}
```

---

## 3. 决策协同机制

### 🤝 协同决策工作流

```
阶段1：AI生成复盘报告
  ↓
  ↓ 自动生成：数据+分析+问题+建议+多方案选择
  ↓
阶段2：用户审核与反馈
  ↓
  ↓ 用户操作：确认/修改/否决+补充业务视角
  ↓
阶段3：迭代优先级排序
  ↓
  ↓ 影响×难度矩阵→P0/P1/P2分级
  ↓
阶段4：行动项自动创建
  ↓
  ↓ 关联到对应工作流负责人+截止日期
  ↓
阶段5：效果追踪闭环
  ↓
  ↓ 下次复盘中验证优化效果
```

### 📊 决策预案模板（AI自动生成）

```json
{
  "decision_proposal": {
    "proposal_id": "DEC_YYYYMMDD_001",
    "title": "关于调整抖音投入比例的决策",
    "background": "抖音ROI仅0.43，远低于B站的1.8，资源错配明显",
    "options": [
      {
        "option_id": "A",
        "option_name": "激进调整",
        "description": "抖音投入从35%降至20%，B站升至40%",
        "expected_impact": "+30%ROI，风险：短期抖音流量波动",
        "risk_level": "medium",
        "implementation_cycle": "2周"
      },
      {
        "option_id": "B",
        "option_name": "稳健调整",
        "description": "抖音投入从35%降至25%，B站升至35%",
        "expected_impact": "+20%ROI，风险低",
        "risk_level": "low",
        "implementation_cycle": "4周"
      },
      {
        "option_id": "C",
        "option_name": "维持现状",
        "description": "暂不调整，继续观察2周",
        "expected_impact": "无提升，机会成本高",
        "risk_level": "low",
        "implementation_cycle": "-"
      }
    ],
    "ai_recommendation": "选项B - 稳健调整",
    "ai_rationale": "稳健调整既能捕获B站的高ROI机会，又避免抖音流量大幅波动的风险，符合内容账号运营的渐进优化原则",
    "user_decision": null,
    "user_comments": null,
    "decision_time": null
  }
}
```

---

## 4. 完整复盘报告输出

### 📋 周度复盘报告结构

```markdown
# 🚀 周度复盘报告 - 第28周（2025-07-14 ~ 2025-07-20）

## 📊 本周数据概览

| 指标 | 本周值 | 目标值 | 达成率 | 环比 |
|-----|-------|-------|-------|-----|
| 发布内容数 | 12条 | 10条 | 120% | +20% |
| 总播放量 | 125万 | 100万 | 125% | +15% |
| 平均互动率 | 7.2% | 8.0% | 90% | +5.2% |
| 新增粉丝 | 2800 | 2500 | 112% | +12% |
| 单条平均工时 | 24.5h | 18h | 73% | -8% |

---

## ✅ 本周亮点（Keep Doing）

1. **L0_HUMAN_GROWTH赛道爆发**
   - 本周5条人性成长内容平均互动率9.8%，远超均值36%
   - 建议：下周该赛道内容占比提升至40%

2. **B站ROI持续领跑**
   - B站粉丝质量综合得分0.72，是抖音的1.7倍
   - 建议：B站资源投入提升至35%

3. **W3拆解质量提升**
   - 标签准确率从78%提升至89%，人工修改量减少40%

---

## ⚠️ 问题诊断（Need Fixing）

### P0 高优先级问题

**问题1：W4改编环节成为瓶颈**
- 现状：AI生成后人工修改比例高达45%，平均耗时6小时
- 根因：提示词模板缺少高质量样例，风格与账号定位匹配度不足
- 影响：每条内容多耗2-3小时，每周累计损失12人时
- 建议方案：
  1. 收集10条已发布的优质内容作为Few-shot样例
  2. 在提示词中明确"风格参照样例X"
  3. 预期效果：人工修改比例降至20%以内

**问题2：Hook质量参差不齐**
- 现状：前3秒跳出率均值52%，优秀内容可达32%
- 根因：开头模板库更新不及时，新的有效Hook未沉淀
- 建议方案：
  1. 从本周Top3内容中提炼Hook模板
  2. 更新W3拆解的Hook特征识别规则
  3. W4生成时强制优先使用Top5 Hook模板

### P1 中优先级问题

**跨平台适配效率低**
- W6环节平均耗时4小时，自动化率仅40%
- 建议：新增平台适配规则引擎，覆盖80%常见适配场景

---

## 🎯 优化建议与行动项

| 优先级 | 行动项 | 负责人 | 截止日期 | 预期效果 |
|-------|-------|-------|---------|---------|
| P0 | 更新W4提示词模板，增加10条优质样例 | 内容运营 | 7/22 | 改编耗时↓40% |
| P0 | 提炼本周Top3 Hook模板，更新模板库 | 内容运营 | 7/21 | 平均完播率↑15% |
| P1 | B站资源投入从25%提升至35%，抖音降至25% | 运营负责人 | 7/22 | 整体ROI↑20% |
| P1 | 创建W6平台适配规则引擎 | 复盘Agent | 7/25 | 适配耗时↓50% |
| P2 | 新增L2_TOOL_REVIEW标签，更新标签体系 | 复盘Agent | 7/23 | 工具类内容分类更精准 |

---

## 🤔 需要用户决策的事项

### 决策1：平台资源调整方案选择

| 选项 | 描述 | 预期ROI提升 | 风险 | AI推荐 |
|-----|------|------------|------|--------|
| A 激进 | 抖音20%，B站40% | +30% | 中（短期流量波动） | ⭐⭐⭐ |
| B 稳健 | 抖音25%，B站35% | +20% | 低 | ⭐⭐⭐⭐⭐（推荐） |
| C 维持 | 保持不变 | 0% | 低（机会成本） | ⭐ |

请选择：A / B / C，或补充您的想法：_____

### 决策2：是否新增L2_TOOL_REVIEW标签

- 背景：工具测评类内容8条数据，平均互动率11%，表现突出
- 收益：更好的分类追踪，针对性优化，预计整体互动+8%
- 成本：需要更新W1-W8所有关联逻辑，约2小时工作量

请确认：✅ 同意新增 / ❌ 暂不新增，原因：_____

---

## 🔮 下周预测与前瞻

基于本周数据趋势，预计下周：
- 总播放量：135-145万（+8~16%）
- 新增粉丝：3000-3200（+7~14%）
- 关键机会：人性成长+清单体组合在小红书有爆发潜力

---

*生成时间：2025-07-21 09:15*
*复盘Agent：V1.0*
*请审核以上内容并回复您的决策，我将自动更新行动项和追踪进度*
```

---

## 5. 复盘迭代闭环机制

### 🔄 优化效果追踪

每条优化建议实施后，复盘Agent自动追踪：

```json
{
  "optimization_tracking": {
    "opt_id": "OPT_001",
    "description": "更新W4提示词模板，增加10条优质样例",
    "implement_date": "2025-07-22",
    "expected_impact": "人工修改比例从45%降至20%",
    "actual_results": {
      "before_value": 0.45,
      "after_1week": 0.28,
      "after_2weeks": 0.22,
      "target_achieved": true,
      "lessons_learned": "样例多样性很重要，需要定期更新样例库"
    },
    "roi_calculation": {
      "implementation_cost_hours": 3,
      "weekly_savings_hours": 12,
      "payback_week": 0.25,
      "roi_multiplier": 16
    }
  }
}
```

### 📚 复盘知识库沉淀

所有复盘结论和优化经验自动沉淀到：
- `/optimization-history/` 目录：按周存储完整复盘报告
- `/pattern-library/` 目录：成功模式与失败教训库
- 标签体系文档：记录每次标签迭代的决策依据

---

## 6. Trae编排集成

### 自动化触发规则

| 规则ID | 触发条件 | 执行动作 |
|-------|---------|---------|
| W9_RULE_001 | 每周一 09:00 | 自动运行周度全量复盘，生成报告，创建"审核复盘报告"待办 |
| W9_RULE_002 | W8周度报告审核通过 | 自动触发W9复盘Agent，关联本周所有数据 |
| W9_RULE_003 | 用户在复盘报告上做出决策 | 自动将决策转化为行动项，分配给对应负责人 |
| W9_RULE_004 | 每条优化实施后第7天 | 自动追踪效果，生成ROI评估报告 |

---

## 7. 与用户的交互协议

### 📨 复盘Agent沟通SOP

1. **报告推送方式**：
   - 周度报告：周一上午通过Trae待办推送
   - 异常警报：实时推送，高亮显示
   - 里程碑复盘：完成后1小时内推送

2. **用户响应方式**：
   - 直接在报告上批注：高亮+评论
   - 简单决策：回复"A/B/C"或"✅同意/❌不同意"
   - 复杂决策：召开15分钟语音会，复盘Agent列席记录

3. **决策生效时间**：
   - 用户确认后，行动项24小时内分配到位
   - 标签体系变更：下周一生效
   - 流程变更：即时生效，Agent同步更新所有工作流

---

*文档结束 — W9复盘Agent是整个系统的大脑，负责让流水线越跑越智能*
