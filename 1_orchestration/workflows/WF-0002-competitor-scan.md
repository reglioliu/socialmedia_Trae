# W1：竞争对手扫描工作流

> 版本：V1.1
> 最后更新：2025-07
> 关联文档：`ai-human-growth-tag-system-v2.md`、`W3-Content-Feature-Extract.md`

---

## 1. 工作流概述

### 目标
发现近3个月涨粉1-10万的新账号，建立对标账号库，为内容创作提供参考。

### 触发频率
**每周一 09:00** 自动化触发

### 人机分工
| 角色 | 职责 |
|-----|------|
| AI Agent | 关键词搜索、筛选条件校验、账号打标、涨粉启动内容识别、生成报告 |
| 运营负责人 | 审核最终结果，决定是否加入对标库 |

### 数据采集来源
| 平台 | 数据来源 | 采集频率 |
|-----|---------|---------|
| 抖音 | 关键词搜索 + 涨粉榜 | 每周一次 |
| 小红书 | 关键词搜索 + 涨粉榜 | 每周一次 |
| B站 | 关键词搜索 + 新人榜 | 每周一次 |
| 视频号 | 关键词搜索（人工辅助） | 每周一次 |

---

## 2. 完整执行步骤

### 步骤1：关键词组合搜索
执行多维度关键词组合搜索，去重后进入筛选。

**搜索关键词配置**：
| 组合类型 | 关键词组合示例 |
|---------|---------------|
| AI+成长类 | AI + 成长/提升/效率/认知/副业 |
| AI+人性类 | 人工智能 + 改变/影响/人性/思维 |
| AI+实操类 | ChatGPT + 使用/实测/教程/工作流 |

### 步骤2：筛选条件校验（必须全部满足）
| 筛选条件 | 阈值要求 | 验证方式 |
|---------|---------|---------|
| 粉丝数范围 | 1万 ≤ X ≤ 10万 | API数据校验 |
| 注册时间 | ≤ 3个月 | 账号主页信息 |
| 近期活跃度 | 近30天发布 ≥ 10条 | 内容发布记录 |
| 内容标签匹配 | L0_AITOOL / L0_MINDSET / L0_CAREER / L0_HUMAN_GROWTH 命中至少1个 | AI打标验证 |

→ **全部通过**：进入步骤3账号打标  
→ **任意不满足**：跳过，记录拒绝原因

### 步骤3：账号画像打标

#### 3.1 基础画像采集
| 字段 | 说明 | 数据来源 |
|-----|------|---------|
| avatar_style | 出镜风格：real_person/digital_human/no_face_voice/cartoon_ip | 账号头像/视频分析 |
| bio_keywords | 简介高频关键词（≥3个） | 账号简介文本提取 |
| update_freq | 更新频率（条/天） | 近30天发布数 ÷ 30 |
| avg_duration | 内容平均时长（秒） | 最近30条视频平均 |
| platform_primary | 主阵地平台 | douyin/xiaohongshu/bilibili/shipinhao |

#### 3.2 内容DNA聚合分析（对最近30条执行W3打标）
| 分析维度 | 说明 |
|---------|------|
| L0_Dominance | L0标签分布占比（Top3记录） |
| L2_Arsenal | L2模板使用分布（Top5记录） |
| Hook_Signature | 重复出现的前3秒话术模式 |
| Entity_Loyalty | 高频使用的实体/工具（Top5） |
| Platform_Dist | 跨平台内容发布分布占比 |

#### 3.3 商业标签判定
| 标签 | 说明 | 判定标准 |
|-----|------|---------|
| business_maturity | 商业成熟度 | BIZ_SEED/BIZ_VALIDATED/BIZ_SCALING/BIZ_MATURITY |
| core_biz_model | 核心变现模式 | MODEL_EDU/MODEL_TOOL/MODEL_SERVICE/MODEL_IP/MODEL_ECOM |

### 步骤4：涨粉启动内容识别
识别该账号第一条互动量突增的内容（点赞/收藏/转发增速拐点）。
→ 对识别出的内容自动触发W3内容特征提取工作流
→ 记录video_fact_id用于数据库关联

### 步骤5：商业成熟度最终校准
对照标签体系文档"第一部分 3.1 商业成熟度"判定标准，完成最终校准。

---

## 3. 标准化输出格式

### 单账号完整数据JSON

```json
{
  "scan_metadata": {
    "scan_id": "W1_SCAN_YYYYMMDD_XXX",
    "scan_date": "YYYY-MM-DD",
    "source_platform": "douyin",
    "scan_operator": "AI_AGENT_01"
  },
  "account_basic": {
    "account_id": "ACC_XXXXXX",
    "account_name": "账号名称",
    "platform": "douyin",
    "follower_count": 52000,
    "register_date": "YYYY-MM-DD",
    "register_days": 65,
    "account_url": "https://xxx.com/xxx"
  },
  "account_portrait": {
    "avatar_style": "real_person",
    "bio_keywords": ["AI工具", "效率提升", "职场成长"],
    "update_freq": 1.2,
    "avg_duration_sec": 58,
    "platform_primary": "douyin"
  },
  "content_dna": {
    "L0_Dominance": {
      "L0_AITOOL": 0.65,
      "L0_HUMAN_GROWTH": 0.25,
      "L0_MINDSET": 0.10
    },
    "L2_Arsenal": {
      "L2_STEP_BY_STEP": 0.45,
      "L2_SECRET": 0.30,
      "L2_CHECKLIST": 0.15,
      "L2_BEFORE_AFTER": 0.10
    },
    "Hook_Signature": "今天给大家揭秘一个...",
    "Entity_Loyalty": ["ChatGPT", "Notion AI", "Cursor"],
    "Platform_Dist": {
      "douyin": 0.60,
      "xiaohongshu": 0.30,
      "bilibili": 0.10
    }
  },
  "business_tags": {
    "business_maturity": "BIZ_VALIDATED",
    "core_biz_model": "MODEL_EDU",
    "monetization_signals": ["课程推广", "社群招募"],
    "commercial_assessment_score": 75
  },
  "growth_milestone": {
    "has_identified_growth_content": true,
    "growth_content_id": "VID_XXXXXX",
    "growth_trigger_date": "YYYY-MM-DD",
    "growth_velocity_30d": 2500,
    "w3_extract_status": "pending"
  },
  "audit_status": {
    "current_status": "pending_review",
    "audit_deadline": "YYYY-MM-DD",
    "audit_note": "",
    "final_decision": null
  }
}
```

### 枚举值参考表（严格与标签体系一致）

| 字段 | 允许值范围 |
|-----|-----------|
| platform / platform_primary | `douyin`, `xiaohongshu`, `bilibili`, `shipinhao` |
| avatar_style | `real_person`, `digital_human`, `no_face_voice`, `cartoon_ip` |
| business_maturity | `BIZ_SEED`, `BIZ_VALIDATED`, `BIZ_SCALING`, `BIZ_MATURITY` |
| core_biz_model | `MODEL_EDU`, `MODEL_TOOL`, `MODEL_SERVICE`, `MODEL_IP`, `MODEL_ECOM` |
| audit_status.current_status | `pending_review`, `approved`, `watch_list`, `rejected` |
| audit_status.final_decision | `add_to_library`, `observe`, `blacklist`, null |

---

## 4. 人工审核节点

### 审核清单（强制4项）

| 审核项 | 通过标准 | 待定条件 | 拒绝条件 |
|-------|---------|---------|---------|
| **内容匹配度** | L0标签组合与我方定位重合度 ≥ 2个 | 重合度 = 1个，需进一步观察 | 重合度 = 0个 |
| **涨粉真实性** | 涨粉曲线平滑，无断崖式暴涨 | 单天涨粉占比 > 50%，需人工核查 | 存在刷粉嫌疑（互动率 < 1%） |
| **商业价值** | business_maturity ≥ BIZ_VALIDATED 或 增长趋势明显 | business_maturity = BIZ_SEED 但内容质量高 | 无变现潜力（纯搬运/无原创） |
| **竞争风险** | 与我方账号定位差异明显 | 有一定重叠但受众不同 | 直接竞争（定位完全相同） |

### 审核决策动作

| 决策 | 后续动作 |
|-----|---------|
| ✅ **通过** | 同步至Notion对标账号标签库 + 写入`account_dim`数据库表 |
| 📋 **待定** | 加入观察列表，下周再次扫描评估 |
| ❌ **拒绝** | 加入黑名单，后续扫描自动过滤 |

---

## 5. 联动检查机制（强制执行）

### 每次执行前必须验证

| 检查项 | 验证内容 | 联动文档位置 | 更新动作（如变更） |
|-------|---------|-------------|------------------|
| 检查1 | L0代码是否有新增/变更 | 标签体系V2 → 第一部分 1. L0 | 更新本工作流步骤2的内容标签命中条件 |
| 检查2 | 附录B2账号打标流程是否变更 | 标签体系V2 → 附录B B2 | 更新本工作流步骤3的打标逻辑 |
| 检查3 | 商业成熟度判定标准是否变更 | 标签体系V2 → 第一部分 3.1 | 更新本工作流步骤5的判定逻辑 |

### 检查结果记录

每次执行前记录：
```
执行日期：YYYY-MM-DD
检查1结果：✓ 无变更 / ⚠️ 已同步更新
检查2结果：✓ 无变更 / ⚠️ 已同步更新
检查3结果：✓ 无变更 / ⚠️ 已同步更新
执行人：签名
```

---

## 6. 每周扫描报告模板

### W1竞争对手扫描周报 - YYYY-MM-DD

#### 📊 本周扫描数据概览

| 指标 | 数值 | 环比变化 |
|-----|------|---------|
| 搜索账号总数 | XXX | ±XX% |
| 通过筛选条件 | XXX | ±XX% |
| 最终审核通过 | XXX | ±XX% |
| 待定观察 | XXX | ±XX% |
| 拒绝拉黑 | XXX | ±XX% |

---

#### 🆕 本周新发现账号详情表

| 序号 | 账号名称 | 平台 | 粉丝数 | 注册时长(天) | L0标签组合 | 商业成熟度 | 涨粉速度(条/天) | 审核结果 | 账号链接 |
|-----|---------|------|-------|------------|-----------|-----------|---------------|---------|---------|
| 1 | XXX | 抖音 | 5.2万 | 65 | [L0_AITOOL, L0_CAREER] | BIZ_VALIDATED | 1.2 | 通过 | [链接] |
| 2 | XXX | 小红书 | 3.8万 | 45 | [L0_HUMAN_GROWTH, L0_MINDSET] | BIZ_SEED | 0.8 | 待定 | [链接] |

---

#### 🏆 Top3深度分析

##### Top1：[账号名称] - 涨粉王
- **涨粉启动内容**：[内容标题] - 发布后7天涨粉XXX
- **内容DNA图谱**：
  - L0主导：L0_AITOOL (65%) > L0_HUMAN_GROWTH (25%)
  - 常用模板：L2_STEP_BY_STEP (45%) > L2_SECRET (30%)
  - 标志性Hook："今天给大家揭秘一个..."
- **可借鉴点**：
  1. [具体分析1]
  2. [具体分析2]
- **改编建议**：[可直接借鉴的内容方向]

##### Top2：[账号名称] - 变现急先锋
- **商业成熟度**：BIZ_SCALING
- **变现模式分析**：[具体分析]
- **可借鉴点**：
  1. [具体分析1]
  2. [具体分析2]

##### Top3：[账号名称] - 赛道新玩家
- **差异化亮点**：[具体分析]
- **潜在威胁评估**：[竞争分析]
- **应对建议**：[策略建议]

---

#### 📈 对标库更新统计
- **累计对标账号总数**：XXX
- **本周新增**：XXX
- **本周移除**：XXX（涨粉停滞/内容质量下降）
- **各平台分布**：抖音XX%，小红书XX%，B站XX%，视频号XX%

---

*报告生成时间：YYYY-MM-DD HH:MM*
*关联工作流：W1-Competitor-Scan*
*关联标签体系：V2*
