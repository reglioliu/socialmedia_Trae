# W2：潜力内容扫描工作流

> 版本：V2.1
> 最后更新：2025-07
> 关联文档：`ai-human-growth-tag-system-v2.md`、`ai-human-growth-workflow-system.md`、`ai-human-growth-orchestration-architecture.md`、`tag-workflow-sync-log.md`

---

## 1. 工作流概述

### 目标
从对标账号和关键词搜索中，每日发现具备强传播潜力的内容，输出改编候选清单。

### 触发频率
**每日 09:00** 自动化触发（通过Trae编排能力）

### 人机分工
| 角色 | 职责 |
|-----|------|
| AI Agent | 扫描、潜力判定、标签打标、评分计算、排序输出、生成Top10报告 |
| 运营负责人 | 从Top10中选择本周要改编的内容（商业判断） |

### 监控来源
| 来源类型 | 说明 | 更新频率 |
|---------|------|---------|
| 已打标对标账号 | account_dim表中的所有账号 | 每日 |
| 关键词搜索 | 每个L0赛道取最新内容Top20 | 每日 |

---

## 2. 完整执行步骤

### 步骤0：联动检查（执行前必须验证）

| 检查项 | 验证内容 | 联动文档位置 | 更新动作（如变更） |
|-------|---------|-------------|------------------|
| 时效性标签规则 | trend_lifecycle/tool_deprecation_risk判定规则 | 标签体系V2 → 第一部分 5 | 更新步骤2时效性过滤逻辑 |
| L0代码列表 | L0赛道是否有新增/变更 | 标签体系V2 → 第一部分 1 | 更新步骤1来源2的L0赛道列表 |
| L2平台适配评级 | L2表格⭐评级是否变更 | 标签体系V2 → 第一部分 1-L2表格 | 更新步骤3平台适配度计算规则 |
| 实体标签词库 | 实体标签JSON是否有新增 | 标签体系V2 → 第一部分 2 | 更新实体识别词库 |

### 步骤1：数据采集

#### 来源1：对标账号新内容监控
- 遍历account_dim表中所有有效账号
- 抓取每个账号昨日发布的所有新内容
- 去重后进入候选池

#### 来源2：L0赛道关键词搜索
| L0赛道 | 搜索关键词方向 |
|-------|---------------|
| L0_AITOOL | AI工具实操、效率提升、自动化工作流 |
| L0_PDV_SYS | 生产力系统、知识管理、第二大脑 |
| L0_CAREER | 职业发展、副业、职场成长 |
| L0_MINDSET | 认知升级、思维模型、心力成长 |
| L0_IDENTITY | 身份叙事、个人品牌、Vlog生活 |
| L0_NEWS | AI热点资讯、行业动态、技术趋势 |
| L0_HUMAN_GROWTH | 人性成长、情绪管理、习惯养成 |

→ 对每个L0赛道取最新内容Top20，去重后进入候选池

### 步骤2：潜力内容判定

#### 基础门槛（必须同时满足）
| 条件 | 阈值 | 验证方式 |
|-----|------|---------|
| 发布时间 | ≤ 7天 | 内容发布时间戳 |
| 播放/阅读量达标 | 抖音/B站 > 1万；小红书/视频号 > 5000 | API数据 |

#### 增速门槛（满足任意一个即可）
| 条件 | 阈值 | 说明 |
|-----|------|------|
| 点赞增速 | 24h内 > 1000/h | 内容热度攀升中 |
| 收藏点赞比 | > 0.3 | 内容价值认可度高 |
| 高需求评论 | Top5评论中出现"求教程"/"怎么做到"类 | 用户明确需求信号 |

#### 时效性过滤（V2新增）
| 时效性标签 | 处理动作 | 说明 |
|-----------|---------|------|
| trend_lifecycle = fading | 潜力评分 × 0.5 | 趋势衰退，降低优先级 |
| tool_deprecation_risk = high | 直接排除 | 工具已过时，无改编价值 |
| content_expire_date < 当前日期 | 直接排除 | 内容已过期 |

### 步骤3：改编适配分计算

**计算公式**：
```
改编适配分 = 平台适配度 × 0.3 + 定位匹配度 × 0.5 + (10 - 改编难度) × 0.2
```

| 计算因子 | 取值范围 | 说明 |
|---------|---------|------|
| 平台适配度 | 1-5分 | 对照标签体系L2表格中目标平台的⭐评级 |
| 定位匹配度 | 1-10分 | 内容L0/L1与账号定位重合度（预配置规则自动评估） |
| 改编难度 | 1-10分 | 1=极易（换标题）到10=极难（需重新拍摄） |

### 步骤4：Top10输出

按改编适配分降序排列，取Top10，每条包含：
- 完整打标结果
- 3个改编角度建议
- 跨平台适配建议

---

## 3. 标准化输出格式

### 单条潜力内容完整JSON

```json
{
  "content_metadata": {
    "scan_id": "W2_SCAN_YYYYMMDD_XXX",
    "content_id": "raw_video_id_XXXX",
    "source_type": "competitor_account|keyword_search",
    "source_account_id": "ACC_XXXXXX",
    "publish_platform": "douyin",
    "publish_time": "YYYY-MM-DD HH:mm:ss",
    "content_url": "https://xxx.com/xxx",
    "content_title": "内容标题原文"
  },
  "core_tags": {
    "l0_code": "L0_AITOOL",
    "l1_code": "L1_TUTORIAL",
    "l2_primary": "L2_STEP_BY_STEP",
    "l2_secondary": "L2_CHECKLIST",
    "hook_type": "result_first"
  },
  "entity_tags": {
    "llm_models": ["ChatGPT", "Claude", "Gemini"],
    "image_tools": ["Midjourney", "Stable Diffusion"],
    "video_tools": ["Runway", "Pika"],
    "office_ai": ["Notion AI", "Copilot"],
    "automation": ["n8n", "Make"],
    "overseas_tools": ["Cursor", "v0.dev"],
    "concepts": ["第二大脑", "知识管理", "Prompt工程"],
    "persona_cn": ["打工人", "自由职业者"],
    "persona_overseas": ["indie hacker", "solopreneur"]
  },
  "performance_tags": {
    "formats": ["face_talk", "screen_record"],
    "duration_sec": 125,
    "platform_origin": "douyin",
    "cross_post_easy": "low|medium|high",
    "format_adapt_need": "none|add_subtitle|change_cover|rerecord_hook|full_remake"
  },
  "monetization_tags": {
    "frontend_signals": ["M_FREE_RES", "M_LOW_TICKET"],
    "backend_model": "B_ONLINE_COURSE",
    "has_private_domain_guide": true
  },
  "timeliness_tags": {
    "trend_lifecycle": "rising|peak|fading|evergreen",
    "tool_deprecation_risk": "low|medium|high",
    "seasonal_fit": "none|back_to_school|year_end|tax_season|spring_festival",
    "content_expire_date": "YYYY-MM-DD"
  },
  "data_metrics": {
    "view_count": 150000,
    "like_count": 8500,
    "comment_count": 320,
    "share_count": 1200,
    "save_count": 4500,
    "save_like_ratio": 0.53,
    "comment_sentiment": "positive|neutral|negative|question",
    "growth_velocity_24h": 1250
  },
  "adaptation_assessment": {
    "adaptation_score": 8.7,
    "platform_fit_score": 5,
    "positioning_match_score": 9,
    "adaptation_difficulty_score": 3,
    "adaptation_angle_suggestions": [
      {
        "strategy_code": "A",
        "strategy_name": "人群置换",
        "description": "打工人→大学生",
        "target_platform": "xiaohongshu",
        "expected_score_boost": 0.8
      },
      {
        "strategy_code": "B",
        "strategy_name": "场景置换",
        "description": "工作→学习",
        "target_platform": "bilibili",
        "expected_score_boost": 0.6
      },
      {
        "strategy_code": "C",
        "strategy_name": "观点对立",
        "description": "AI是机会→AI是陷阱",
        "target_platform": "douyin",
        "expected_score_boost": 1.0
      }
    ]
  },
  "ranking_info": {
    "daily_rank": 3,
    "is_top10": true,
    "selection_status": "pending|selected|not_selected",
    "w4_task_id": null
  }
}
```

### 枚举值参考表（严格与标签体系一致）

| 字段组 | 枚举值范围 |
|-------|-----------|
| L0代码 | `L0_AITOOL`, `L0_PDV_SYS`, `L0_CAREER`, `L0_MINDSET`, `L0_IDENTITY`, `L0_NEWS`, `L0_HUMAN_GROWTH` |
| L1代码 | `L1_DEMO`, `L1_TUTORIAL`, `L1_WORKFLOW`, `L1_COMPARISON`, `L1_MYTHBUST`, `L1_SYSTEM`, `L1_PROOF`, `L1_ANXIETY`, `L1_OPINION`, `L1_SELF_AWARENESS`, `L1_EMOTION_MGMT`, `L1_HABIT_STACK`, `L1_DECISION`, `L1_MEANING`, `L1_SOCIAL` |
| L2模板 | 共17种，详见标签体系 |
| Hook类型 | `result_first`, `question`, `statement`, `controversy`, `fear`, `curiosity` |
| 内容格式 | `face_talk`, `screen_record`, `vlog`, `slides`, `digital_human`, `stock_broll`, `split_screen`, `text_overlay` |
| 时效性状态 | `rising`, `peak`, `fading`, `evergreen` |

---

## 4. 跨平台适配建议规则

对照标签体系L2表格的⭐评级，自动推荐最适合的平台：

### 小红书优先（⭐≥4）
- L2_CHECKLIST ⭐⭐⭐⭐⭐
- L2_SECRET ⭐⭐⭐⭐⭐
- L2_PROMPT_STACK ⭐⭐⭐⭐⭐

### 抖音优先（⭐≥4）
- L2_BEFORE_AFTER ⭐⭐⭐⭐⭐
- L2_CHALLENGE ⭐⭐⭐⭐⭐
- L2_MYTHBUST ⭐⭐⭐⭐⭐

### B站优先（⭐≥4）
- L2_STEP_BY_STEP ⭐⭐⭐⭐⭐
- L2_TOOL_CHAIN ⭐⭐⭐⭐⭐
- L2_ERROR_FIX ⭐⭐⭐⭐⭐

### 视频号优先（⭐≥4）
- L2_BEFORE_AFTER ⭐⭐⭐⭐
- L2_CHECKLIST ⭐⭐⭐⭐

---

## 5. 人工审核节点

### 审核任务
从Top10中选择本周要改编的内容

### 审核清单（强制4项）
- [ ] 改编适配分是否真实合理
- [ ] 改编角度是否有足够差异化
- [ ] 是否有版权/伦理风险
- [ ] 与近期已改编内容是否重复

### 决策动作
| 决策 | 后续动作 |
|-----|---------|
| ✅ **选中改编** | 自动创建W4改编任务 + 触发W3内容特征提取 |
| 📋 **备选** | 放入下周候选池，标记优先级 |
| ❌ **排除** | 标记排除原因，不再推荐 |

---

## 6. 每日扫描报告模板

### W2潜力内容扫描日报 - YYYY-MM-DD

#### 今日潜力内容 Top10（按改编适配分排序）

| 排名 | 内容标题 | 来源账号 | 平台 | L0/L1/L2 | 改编适配分 | 核心改编建议 | 人工选择 |
|-----|---------|--------|------|----------|----------|------------|---------|
| 1 | 用ChatGPT 5分钟写完周报 | @AI效率君 | 抖音 | L0_AITOOL/L1_TUTORIAL/L2_STEP_BY_STEP | 8.7 | 人群置换：打工人→大学生 | ⬜ |
| 2 | 我的Notion第二大脑搭建全流程 | @知识管理达人 | 小红书 | L0_PDV_SYS/L1_WORKFLOW/L2_CHECKLIST | 8.5 | 场景置换：工作→学习 | ⬜ |
| 3 | ... | ... | ... | ... | ... | ... | ⬜ |

---

#### 今日数据概览
- 扫描对标账号数：XXX
- 扫描新内容总数：XXX
- 通过基础门槛：XXX
- 通过增速门槛：XXX
- 最终进入Top10：XXX

---

#### 改编策略建议

##### 本周重点改编方向
1. L2_CHECKLIST + L0_HUMAN_GROWTH 组合（小红书适配度最高）
2. L2_BEFORE_AFTER + L1_EMOTION_MGMT 组合（抖音传播力最强）

##### 高风险预警
- tool_deprecation_risk=high 建议排除：[内容列表]
- trend_lifecycle=fading 建议谨慎改编：[内容列表]

---

## 7. Trae编排集成

### 自动化触发配置
| 规则项 | 配置内容 |
|-------|---------|
| 触发时机 | Cron @ 每日 09:00 |
| 执行动作1 | 调用AI Agent执行本工作流完整流程 |
| 执行动作2 | 将Top10结果写入项目资料库 |
| 执行动作3 | 创建待办"审核今日潜力内容Top10"→分配给运营负责人 |
| 执行动作4 | 人工审核通过后，自动创建W4改编任务 |

### 待办流转规则
| 触发条件 | 执行动作 |
|---------|---------|
| 待办状态="审核通过" 且 标题包含"潜力内容审核" | 1. 自动创建W4改编任务<br>2. 自动创建W3内容特征提取任务<br>3. 写入Notion潜力内容库 |

---

## 8. 数据库字段映射

本工作流输出可直接写入`video_fact`表：

| 输出字段路径 | 数据库字段 | 类型 |
|-------------|----------|------|
| content_metadata.content_id | raw_video_id | VARCHAR(100) |
| content_metadata.publish_platform | platform | VARCHAR(20) |
| content_metadata.source_account_id | account_id | VARCHAR(100) |
| core_tags.l0_code | l0_code | VARCHAR(20) |
| core_tags.l1_code | l1_code | VARCHAR(20) |
| core_tags.l2_primary | l2_primary | VARCHAR(20) |
| core_tags.hook_type | hook_type | VARCHAR(20) |
| entity_tags | entities | JSONB |
| performance_tags.formats | formats | JSONB |
| performance_tags.cross_post_easy | cross_post_easy | VARCHAR(10) |
| timeliness_tags.* | 对应字段 | 见标签体系 |
| data_metrics.* | 对应字段 | NUMBER/DECIMAL |
| adaptation_assessment.adaptation_score | adaptation_score | DECIMAL(3,1) |

---

*文档结束 — 严格遵循四个关联文档的所有规范*
