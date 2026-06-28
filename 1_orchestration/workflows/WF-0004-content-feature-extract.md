# W3：内容特征提取工作流

> 版本：V1.1
> 最后更新：2025-07
> 关联文档：`ai-human-growth-tag-system-v2.md`、`ai-human-growth-workflow-system.md`、`W1-Competitor-Scan.md`、`W2-Potential-Content-Scan.md`

---

## 1. 工作流概述

### 目标
对潜力内容进行结构化拆解，为W4/W5改编提供精准参考依据。

### 触发方式
| 触发源 | 说明 |
|-------|------|
| W1自动触发 | 识别到账号的"涨粉启动内容"后自动触发 |
| W2自动触发 | 潜力内容被选中改编后自动触发 |
| 手动触发 | 运营人员手动指定内容进行拆解 |

### 执行模式
- **单内容处理**：逐条内容独立拆解
- **批量并行处理**：支持最多20条内容同时拆解（Workflow Pipeline模式）

### 人机分工
| 角色 | 职责 |
|-----|------|
| AI Agent | 全自动结构化拆解（标题/开头/正文/结尾/评论区/实体识别） |
| 运营人员 | 审核拆解质量，补充遗漏特征 |

---

## 2. 详细拆解步骤

### 分析维度总览

本工作流对单条内容执行6个维度的深度拆解：

| 拆解维度 | 分析目标 | 输出产物 |
|---------|---------|---------|
| 标题结构分析 | 识别爆款标题公式 | 标题公式标签 + 3个备选标题 |
| 开头Hook分析 | 识别高转化率开头模式 | Hook类型标签 + 开头脚本模板 |
| 正文结构分析 | 识别内容组织模式和L2模板 | 时间轴分段 + L2模板标签 |
| 结尾CTA分析 | 识别行动指令和转化模式 | CTA类型标签 + 结尾模板 |
| 评论区洞察 | 提取用户真实需求和痛点 | 需求关键词列表 + 改编线索 |
| 实体识别 | 识别内容中使用的工具/概念/人群 | 实体标签集合 |

---

### 步骤1：标题结构分析

| 提取特征 | 说明 | 取值/示例 |
|---------|------|---------|
| 标题字数 | 字符数统计 | 15-25字为最佳区间 |
| 数字使用 | 是否包含数字及位置 | 有（开头/中间/结尾）/ 无 |
| 情绪词类型 | 标题传递的情绪类型 | 好奇/焦虑/共鸣/争议/惊喜 |
| 标题公式 | 识别所属的爆款标题类型 | How-To/List/Question/Controversy/Result-First |

**输出数据结构**：
```json
{
  "title_analysis": {
    "original_title": "原文标题",
    "char_count": 24,
    "has_number": true,
    "number_position": "开头|中间|结尾",
    "emotion_type": "好奇",
    "title_formula": "Result-First",
    "emoji_used": ["🚀", "💡"],
    "keyword_density": {
      "AI": 2,
      "效率": 1
    }
  }
}
```

---

### 步骤2：开头分析（前3秒/前3行）

| 提取特征 | 说明 | 取值/示例 |
|---------|------|---------|
| Hook类型 | 钩子所属类型 | result_first/question/statement/controversy/fear/curiosity |
| 钩子时长 | 文字版：行数；视频版：秒数 | 3行 / 2.5秒 |
| 反常识元素 | 是否包含反常识表述 | 有/无 + 具体内容 |
| 核心冲突抛出时机 | 是否在前3秒/前3行抛出 | 是/否 |

**输出数据结构**：
```json
{
  "hook_analysis": {
    "hook_type": "result_first",
    "hook_duration_sec": 2.5,
    "hook_line_count": 3,
    "has_counter_intuitive": true,
    "conflict_within_threshold": true,
    "hook_text_original": "我用AI把工作效率提升了300%，这是我的秘密...",
    "hook_pattern_score": 8.5
  }
}
```

---

### 步骤3：正文结构分析

| 提取特征 | 说明 | 取值/示例 |
|---------|------|---------|
| 信息密度 | 每10秒/每100字的知识点数量 | 2.3个/10秒 |
| 转折次数 | "但是/其实/关键在于"等转折词出现次数 | 3次 |
| 案例/数据使用 | 具体案例或数据出现次数 | 2次 |
| L2模板识别 | 对照17种L2模板的识别特征 | L2_STEP_BY_STEP |
| 分段结构 | 按时间轴标注的段落结构 | 时间轴数组 |

**输出数据结构**：
```json
{
  "body_analysis": {
    "total_duration_sec": 125,
    "info_density_per_10sec": 2.3,
    "transition_count": 3,
    "case_data_count": 2,
    "l2_template_primary": "L2_STEP_BY_STEP",
    "l2_template_secondary": "L2_CHECKLIST",
    "timeline_segments": [
      {
        "segment_name": "痛点引入",
        "start_time_sec": 0,
        "end_time_sec": 15,
        "duration_sec": 15,
        "key_points": ["痛点描述1", "痛点描述2"],
        "l2_pattern_match": 0.85
      },
      {
        "segment_name": "步骤演示",
        "start_time_sec": 15,
        "end_time_sec": 100,
        "duration_sec": 85,
        "key_points": ["步骤1", "步骤2", "步骤3"],
        "l2_pattern_match": 0.92
      },
      {
        "segment_name": "总结升华",
        "start_time_sec": 100,
        "end_time_sec": 125,
        "duration_sec": 25,
        "key_points": ["核心结论"],
        "l2_pattern_match": 0.78
      }
    ],
    "structure_type": "linear_steps"
  }
}
```

---

### 步骤4：结尾分析

| 提取特征 | 说明 | 取值/示例 |
|---------|------|---------|
| 是否有行动指令 | 结尾是否包含明确的CTA | 有/无 |
| 行动指令类型 | CTA的具体类型 | 关注/评论/点击链接/领取资料/私信 |
| 引导私域 | 是否包含引流私域的信号 | 是/否 |
| CTA文本 | 行动指令的原文提取 | "关注我，评论区扣1领取" |

**输出数据结构**：
```json
{
  "cta_analysis": {
    "has_action_instruction": true,
    "instruction_types": ["关注", "评论", "领取资料"],
    "guides_private_domain": true,
    "cta_text_original": "关注我，评论区扣1领取完整提示词",
    "cta_placement": "结尾",
    "private_domain_signal": "M_FREE_RES"
  }
}
```

---

### 步骤5：评论区洞察（基于Top10高赞评论）

| 提取特征 | 说明 |
|---------|------|
| 高赞评论关键词 | Top10评论中的高频词 |
| 用户痛点词云 | 用户表达的核心痛点汇总 |
| "求XXX"类需求 | 用户明确提出的教程/工具/方法需求（直接改编线索） |

**输出数据结构**：
```json
{
  "comment_insights": {
    "sample_size": 50,
    "top_comments_analyzed": 10,
    "keyword_frequency": {
      "教程": 15,
      "具体怎么做": 12,
      "求链接": 8,
      "太实用了": 6
    },
    "user_pain_points": ["不会写提示词", "不知道具体步骤", "工具找不到"],
    "adaptation_leads": [
      {
        "lead_type": "tutorial_request",
        "content": "求详细教程",
        "upvotes": 234,
        "adaptation_priority": "high"
      },
      {
        "lead_type": "tool_request",
        "content": "想知道用的什么工具",
        "upvotes": 189,
        "adaptation_priority": "high"
      }
    ],
    "sentiment_distribution": {
      "positive": 0.75,
      "neutral": 0.15,
      "negative": 0.05,
      "question": 0.05
    }
  }
}
```

---

### 步骤6：实体识别（词库严格同步标签体系）

**实体识别词库（V2完整版本）**：
```json
{
  "llm_models": ["ChatGPT", "Claude", "Gemini", "DeepSeek", "Groq", "Qwen", "Llama", "Perplexity", "Mistral", "Kimi", "智谱GLM", "文心一言"],
  "image_tools": ["Midjourney", "Stable Diffusion", "DALL-E", "Leonardo", "Fooocus", "即梦", "通义万相"],
  "video_tools": ["Runway", "Pika", "Sora", "Kling", "HeyGen", "Luma", "可灵", "即创"],
  "office_ai": ["Notion AI", "Copilot", "Gamma", "Tome", "WPS AI", "飞书AI", "钉钉AI"],
  "automation": ["n8n", "Zapier", "Make", "Coze", "Dify", "Flowise", "扣子", "FastGPT"],
  "overseas_tools": ["Cursor", "v0.dev", "Lovable", "Claude Code", "Windsurf", "Manus", "Perplexity"],
  "concepts": ["第二大脑", "知识管理", "多巴胺", "内耗", "心流", "数字极简", "Prompt工程", "RAG", "Agent", "微调", "上下文工程", "AI工作流"],
  "persona_cn": ["打工人", "大学生", "宝妈", "程序员", "自由职业者", "ADHD", "自媒体人", "中小企业主"],
  "persona_overseas": ["indie hacker", "solopreneur", "digital nomad", "bootstrapper", "maker", "founder"]
}
```

⚠️ **重要联动**：标签体系实体标签JSON有新增时，本词库必须同步更新！

**输出数据结构**：
```json
{
  "entity_recognition": {
    "llm_models": ["ChatGPT", "Claude"],
    "image_tools": [],
    "video_tools": [],
    "office_ai": ["Notion AI"],
    "automation": ["n8n"],
    "overseas_tools": ["Cursor"],
    "concepts": ["AI工作流", "自动化", "Prompt工程"],
    "persona_cn": ["打工人"],
    "persona_overseas": [],
    "total_entities_found": 7,
    "entity_density_score": 0.85
  }
}
```

---

## 3. 完整拆解结果JSON

```json
{
  "extract_metadata": {
    "extract_id": "W3_EXTRACT_YYYYMMDD_XXXX",
    "source_content_id": "VID_XXXXXX",
    "source_workflow": "W1|W2|MANUAL",
    "extract_start_time": "YYYY-MM-DD HH:mm:ss",
    "extract_end_time": "YYYY-MM-DD HH:mm:ss",
    "extract_duration_sec": 120,
    "extract_agent_version": "v2.1",
    "quality_score": 8.8
  },
  "content_basic_info": {
    "content_title": "内容标题",
    "content_url": "https://xxx.com/xxx",
    "source_platform": "douyin",
    "publish_time": "YYYY-MM-DD HH:mm:ss",
    "content_duration_sec": 125,
    "author_account_id": "ACC_XXXXXX"
  },
  "title_analysis": {
    "original_title": "原文标题",
    "char_count": 24,
    "has_number": true,
    "number_position": "开头",
    "emotion_type": "好奇",
    "title_formula": "Result-First",
    "emoji_used": ["🚀", "💡"],
    "keyword_density": {}
  },
  "hook_analysis": {
    "hook_type": "result_first",
    "hook_duration_sec": 2.5,
    "has_counter_intuitive": true,
    "conflict_within_threshold": true,
    "hook_text_original": "..."
  },
  "body_analysis": {
    "info_density_per_10sec": 2.3,
    "transition_count": 3,
    "case_data_count": 2,
    "l2_template_primary": "L2_STEP_BY_STEP",
    "timeline_segments": []
  },
  "cta_analysis": {
    "has_action_instruction": true,
    "instruction_types": ["关注", "评论", "领取资料"],
    "guides_private_domain": true,
    "cta_text_original": "..."
  },
  "comment_insights": {
    "top_comments_analyzed": 10,
    "keyword_frequency": {},
    "user_pain_points": [],
    "adaptation_leads": [],
    "sentiment_distribution": {}
  },
  "entity_recognition": {
    "llm_models": [],
    "image_tools": [],
    "video_tools": [],
    "office_ai": [],
    "automation": [],
    "overseas_tools": [],
    "concepts": [],
    "persona_cn": [],
    "persona_overseas": [],
    "total_entities_found": 0
  },
  "core_tags_summary": {
    "l0_code": "L0_AITOOL",
    "l1_code": "L1_TUTORIAL",
    "l2_primary": "L2_STEP_BY_STEP",
    "hook_type": "result_first"
  },
  "audit_info": {
    "audit_status": "pending_review|approved|needs_correction|low_quality",
    "auditor": null,
    "audit_time": null,
    "correction_notes": "",
    "template_library_update_applied": false
  }
}
```

---

## 4. 内容拆解卡片（Markdown格式）

### 内容拆解卡片 - [内容标题]

> 内容ID：[ID] | 来源平台：[平台] | 发布时间：[日期]

#### 🎯 核心标签表格

| L0 | L1 | L2 | Hook类型 |
|----|----|----|---------|
| L0_HUMAN_GROWTH | L1_EMOTION_MGMT | L2_CHECKLIST | result_first |

#### 📝 标题分析
- 字数：XX字
- 数字使用：有/无（位置：开头/中间/结尾）
- 情绪类型：好奇/共鸣/焦虑/争议
- 标题公式：How-To / List / Question / Controversy / Result-First
- 使用Emoji：[🚀, 💡]

#### 🎣 开头Hook（前3秒/前3行）
- Hook类型：result_first / question / statement / controversy / fear / curiosity
- 时长：X秒 / X行
- [✓/✗] 3秒内抛出核心冲突
- [✓/✗] 有反常识元素
> 原文："开头话术原文..."

#### 📄 正文结构（时间轴）
```
[0:00-0:15] 痛点引入：打工人都在加班，效率低下...
[0:15-0:40] 步骤1：用ChatGPT写初稿，3个提示词分享...
[0:40-1:10] 步骤2：用Claude优化格式，一键排版...
[1:10-1:20] 总结：3个工具省80%时间...
```
- 信息密度：每10秒2.3个知识点
- 转折次数：3次
- 案例/数据使用：2次
- L2模板：L2_STEP_BY_STEP

#### 🎬 结尾CTA
- 行动指令：关注 + 评论区扣1领取资料
- [✓/✗] 引导私域
> 原文："关注我，评论区扣1领取完整提示词..."

#### 💬 评论区洞察

**Top10高赞评论关键词**：`教程` `具体怎么做` `求链接` `太实用了`

**用户痛点词云**：不会写提示词、不知道具体步骤、工具找不到

**直接改编线索**：
- "求详细教程"（点赞234）⭐⭐⭐
- "想知道用的什么工具"（点赞189）⭐⭐⭐
- "能不能出个一步步的"（点赞156）⭐⭐

#### 🏷️ 实体识别
- LLM模型：ChatGPT, Claude
- 办公AI：Notion AI
- 自动化工具：n8n
- 海外工具：Cursor
- 概念：AI工作流, 自动化, Prompt工程
- 人群：打工人

---

*拆解完成时间：2025-XX-XX | 拆解人：AI | 人工审核状态：待审核*

---

## 5. 模板库自动更新机制

每完成N条内容拆解后（默认N=10），自动执行以下模板库更新：

### 标题公式库更新
- **路径**：`/docs/template-library/title-formulas.md`
- **规则**：去重后追加新发现的标题公式，按成功率排序
- **记录字段**：公式名称、结构示例、适用L0、平均播放、使用次数

### 开头Hook库更新
- **路径**：`/docs/template-library/hook-templates.md`
- **规则**：按Hook类型分类存储，记录成功率和适用场景
- **记录字段**：Hook类型、模板文本、适用L1、平均完播率

### 结尾CTA库更新
- **路径**：`/docs/template-library/cta-templates.md`
- **规则**：按行动指令类型分类，记录转化率
- **记录字段**：CTA类型、模板文本、适用平台、平均转化率

---

## 6. 人工审核节点

### 审核清单（强制4项）
- [ ] **标签准确性**：L0/L1/L2/Hook类型标签是否正确
- [ ] **实体识别完整性**：有无遗漏的工具/概念/人群实体
- [ ] **结构拆解合理性**：正文时间轴分段是否准确，信息密度计算是否合理
- [ ] **评论区洞察价值**：是否提取到可直接改编的真实需求线索

### 审核后动作
| 决策 | 后续动作 |
|-----|---------|
| ✅ **通过** | 标记为"已审核"，存入内容分析库 + 触发模板库更新检查 |
| 🔄 **需修正** | 人工修正标签/拆解内容后重新入库 |
| ❌ **低质量** | 标记为"参考价值低"，不进入模板库，不推荐改编 |

---

## 7. 联动检查机制

| 检查项 | 验证内容 | 联动文档位置 | 更新动作（如变更） |
|-------|---------|-------------|------------------|
| 实体标签词库 | 实体标签JSON是否有新增/变更 | 标签体系V2 → 第一部分 2 | 更新本工作流步骤6的识别词库 |
| Hook类型枚举 | Hook_Type值范围是否变更 | 标签体系V2 → 第一部分 4 | 更新本工作流步骤2的Hook类型枚举 |
| L2识别特征 | L2表格中各模板的识别特征是否变更 | 标签体系V2 → 第一部分 1-L2表格 | 更新本工作流步骤3的L2模板识别规则 |

---

*文档结束 — 关联标签体系文档：ai-human-growth-tag-system-v2.md*
