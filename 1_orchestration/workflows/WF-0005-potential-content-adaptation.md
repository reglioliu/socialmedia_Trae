# W4/W5：内容改编工作流

> 版本：V1.1
> 最后更新：2025-07
> 关联文档：`ai-human-growth-tag-system-v2.md`、`W2-Potential-Content-Scan.md`、`W3-Content-Feature-Extract.md`

---

## W4：潜力内容改编

### 1. 工作流概述

#### 目标
将W2输出的潜力内容，改编为适配账号定位和多平台的原创内容稿。

#### 触发方式
W2人工选中"潜力内容"后自动创建任务。

#### 人机分工
| 角色 | 职责 |
|-----|------|
| AI Agent | 基于W3拆解结果，生成4平台版本的内容草稿 |
| 运营人员 | 人工审核（4项强制检查）+ 终审确认 |

---

### 2. 改编策略矩阵

| 策略代码 | 策略名称 | 操作描述 | 适用L2模板 | 改编难度 |
|---------|---------|---------|-----------|---------|
| A | 人群置换 | 原面向"打工人"→改编为"大学生/宝妈/自由职业者" | L2_STEP_BY_STEP, L2_USE_CASE | ★★ |
| B | 场景置换 | 原场景"工作提效"→改编为"学习提效/生活管理" | L2_TOOL_CHAIN, L2_WORKFLOW | ★★★ |
| C | 观点对立 | 原观点"AI是机会"→改编为"AI是陷阱，除非…" | L2_MYTHBUST, L2_HOT_TAKE | ★★★★ |
| D | 深度降维 | 原内容"宏观趋势"→改编为"具体操作步骤" | L1_OPINION→L1_TUTORIAL | ★★★ |

#### 改编友好度优先级（来自L1_HUMAN_GROWTH表格⭐评级）

| 优先级 | L1标签 | 友好度评级 |
|-------|--------|-----------|
| ⭐⭐⭐⭐⭐ | L1_EMOTION_MGMT, L1_HABIT_STACK | 最易改编 |
| ⭐⭐⭐⭐ | L1_SELF_AWARENESS, L1_SOCIAL | 较易改编 |
| ⭐⭐⭐ | L1_DECISION, L1_MEANING | 中等难度 |

---

### 3. AI辅助生成：输入输出

#### 输入数据（来自W2+W3）

```json
{
  "adaptation_input": {
    "source_content": {
      "content_id": "VID_XXXXXX",
      "content_title": "原内容标题",
      "source_platform": "douyin",
      "l0_code": "L0_AITOOL",
      "l1_code": "L1_TUTORIAL",
      "l2_primary": "L2_STEP_BY_STEP",
      "hook_type": "result_first"
    },
    "w3_extract": {
      "extract_id": "W3_EXTRACT_XXXX",
      "core_insights": ["核心观点1", "核心观点2", "核心观点3"],
      "title_analysis": {},
      "hook_analysis": {},
      "body_analysis": {},
      "cta_analysis": {},
      "entity_recognition": {}
    },
    "adaptation_config": {
      "strategy_code": "A|B|C|D",
      "strategy_name": "人群置换",
      "target_persona": "大学生",
      "target_platforms": ["douyin", "xiaohongshu", "bilibili", "shipinhao"],
      "account_positioning": "AI工具实操分享"
    }
  }
}
```

#### 输出内容稿结构

```json
{
  "adaptation_output": {
    "adaptation_id": "W4_ADAPT_YYYYMMDD_XXXX",
    "source_content_id": "VID_XXXXXX",
    "strategy_used": "A",
    "target_persona": "大学生",
    "version_history": [
      {
        "platform": "douyin",
        "adaptation_score": 8.7,
        "content_draft": {
          "title_options": [
            "备选标题1",
            "备选标题2",
            "备选标题3"
          ],
          "hook_script": "前3秒开头脚本",
          "body_script": [
            {
              "segment_name": "引入",
              "duration_sec": 15,
              "content_text": "分段内容文本"
            }
          ],
          "cta_script": "结尾行动指令",
          "hashtags": ["#AI工具", "#效率提升", "#大学生活"],
          "cover_image_concept": "封面图设计概念描述"
        },
        "platform_specific_tips": {
          "video_ratio": "9:16",
          "max_duration_sec": 60,
          "recommended_post_time": "11:00-13:00"
        }
      }
    ],
    "differentiation_analysis": {
      "vs_original_content": "与原内容的差异化说明",
      "unique_value_added": "新增的独特价值点",
      "copyright_risk_assessment": "low|medium|high"
    },
    "audit_status": {
      "current_status": "pending_review",
      "fact_check_passed": null,
      "ai_taste_removed": null,
      "brand_consistent": null,
      "copyright_safe": null,
      "final_approval": null
    }
  }
}
```

---

### 4. 人工审核清单（4项强制检查）

| 检查项 | 通过标准 | 失败处理 |
|-------|---------|---------|
| ✅ 事实核查 | 所有数据、工具名称、案例引用准确无误 | 修正错误信息，必要时重新生成 |
| ✅ 去AI味 | 加入个人经历/口语化表达，避免过于书面化 | 人工润色，增加真实感 |
| ✅ 品牌一致性 | 内容调性与账号定位一致，无冲突 | 调整文案风格，确保品牌统一 |
| ✅ 版权风险 | 不过度借鉴原内容表达，引用规范 | 重写相似度过高的段落 |

---

### 5. 四平台版本规范

#### ✅ 小红书版规范
| 规范项 | 要求 | 最适配L2模板 |
|-------|------|--------------|
| 标题长度 | ≤20字，可加emoji | L2_CHECKLIST ⭐⭐⭐⭐⭐ |
| 封面比例 | 3:4竖版 | L2_SECRET ⭐⭐⭐⭐⭐ |
| 正文分段 | 每段≤3行，空行分隔 | L2_PROMPT_STACK ⭐⭐⭐⭐⭐ |
| 话题标签 | 5-10个，混合大小标签 | |
| 内容调性 | 干货感、实测感、亲测有效 | |

#### ✅ 抖音版规范
| 规范项 | 要求 | 最适配L2模板 |
|-------|------|--------------|
| 标题长度 | ≤30字，强调情绪冲突 | L2_BEFORE_AFTER ⭐⭐⭐⭐⭐ |
| 开头节奏 | 前3秒必须有Hook，每5秒一个信息点 | L2_CHALLENGE ⭐⭐⭐⭐⭐ |
| 视频时长 | 30-60秒最佳 | L2_MYTHBUST ⭐⭐⭐⭐⭐ |
| 结尾要求 | 强行动指令（关注/评论/收藏） | |
| 内容调性 | 快节奏、强情绪、高干货密度 | |

#### ✅ B站版规范
| 规范项 | 要求 | 最适配L2模板 |
|-------|------|--------------|
| 标题长度 | 可稍长（≤30字），强调深度完整 | L2_STEP_BY_STEP ⭐⭐⭐⭐⭐ |
| 开头铺垫 | 可稍长铺垫（5-10秒）建立预期 | L2_TOOL_CHAIN ⭐⭐⭐⭐⭐ |
| 正文深度 | 允许更深度讲解，技术细节更丰富 | L2_ERROR_FIX ⭐⭐⭐⭐⭐ |
| 结尾引导 | 引导"一键三连"+评论区讨论互动 | |
| 内容调性 | 专业、深度、系统化 | |

#### ✅ 视频号版规范
| 规范项 | 要求 | 最适配L2模板 |
|-------|------|--------------|
| 标题风格 | 强调朋友圈转发价值 | L2_BEFORE_AFTER ⭐⭐⭐⭐ |
| 内容时长 | ≤60秒最佳 | L2_CHECKLIST ⭐⭐⭐⭐ |
| 结尾行动 | 必须有"转发给朋友"类指令 | |
| 内容调性 | 实用、普适、易传播 | |

---

## W5：大V内容改编

### 1. 工作流概述

#### 目标
将成熟大V（粉丝>50万）的爆款内容，改编为适配账号层级的独创内容。

#### 大V选择标准
| 筛选条件 | 阈值要求 |
|---------|---------|
| 粉丝数量 | > 50万 |
| 近期活跃度 | 近30天≥3条点赞>10万的内容 |
| 主题相关性 | 主题相关但受众不同（避免直接竞争） |
| 改编可行性 | 有明确的角度降维/细分空间 |

---

### 2. 改编核心原则（3种）

| 原则代码 | 原则名称 | 说明 | 示例 |
|---------|---------|------|------|
| P1 | 角度降维 | 大V有信任背书，你用"我在学XXX"的新手角度 | "看了@XXX的视频，我实测后发现..." |
| P2 | 人群细分 | 大V面向广泛人群，你面向特定细分人群 | 大V讲"AI改变工作"→你讲"AI让产品经理少加班" |
| P3 | 深度反转 | 大V讲"是什么"，你讲"怎么用/有什么坑" | 大V推荐工具→你写"用了一周，这3个坑一定要注意" |

---

### 3. 引用规范（避免抄袭风险）

| 引用方式 | 规范要求 | 示例 |
|---------|---------|------|
| ✅ 正面引用 | 明确标注原作者，用"实测/验证"的角度 | "@XXX 前几天分享的XXX方法，我实测后发现..." |
| ✅ 观点延伸 | 在原观点基础上补充新的角度或案例 | "关于XXX说的XXX，我想补充一个很多人没注意到的点..." |
| ❌ 禁止行为 | 直接搬运正文、直接翻译海外内容不注明来源 | |

---

### 4. W5输出格式

```json
{
  "w5_adaptation_output": {
    "adaptation_id": "W5_ADAPT_YYYYMMDD_XXXX",
    "source_influencer": {
      "account_name": "@大V账号名",
      "account_id": "ACC_XXXXXX",
      "follower_count": 1250000,
      "platform": "douyin"
    },
    "original_content": {
      "content_id": "VID_XXXXXX",
      "content_title": "原内容标题",
      "publish_time": "YYYY-MM-DD",
      "core_viewpoint": "原内容核心观点"
    },
    "adaptation_principle": "P1|P2|P3",
    "platform_versions": [
      {
        "platform": "douyin",
        "content_draft": {}
      }
    ],
    "differentiation_analysis": {
      "angle_differentiation": "与原内容的差异化说明",
      "value_added": "新增的独特价值/案例/角度",
      "copyright_assessment": "low",
      "citation_text": "用于评论区的感谢/引用文案"
    }
  }
}
```

---

## 联动检查机制（W4/W5通用）

| 检查项 | 验证内容 | 联动文档位置 | 更新动作（如变更） |
|-------|---------|-------------|------------------|
| 改编友好度评级 | L1_HUMAN_GROWTH的⭐评级是否变更 | 标签体系V2 → L1表格 | 更新本工作流策略选择优先级 |
| L2平台适配评级 | L2表格的⭐评级是否变更 | 标签体系V2 → L2表格 | 更新四平台版本的最适L2推荐 |
| Hook类型枚举 | Hook_Type值范围是否变更 | 标签体系V2 → 第一部分 4 | 更新提示词模板的Hook类型要求 |

---

## Trae待办流转规则

### 当W4/W5待办状态变更为"审核通过"时，自动触发：

| 下游任务 | 说明 | 分配对象 |
|---------|------|---------|
| W6跨平台适配任务 | 基于已审核的内容稿，进行跨平台适配改写 | 内容运营 |
| W7发布排期任务 | 基于4平台版本内容，自动计算最佳发布时间 | 内容运营 |
| 设计Brief任务 | 提取封面设计需求，生成设计 Brief | 设计师 |

---

*文档结束 — 关联标签体系文档：ai-human-growth-tag-system-v2.md*
