# AI + 人性成长赛道：全量标签体系 V2

> 版本：V2（在V1基础上迭代）
> 最后更新：2025-07
> 关联工作流文档：`ai-human-growth-workflow-system.md`

---

## 迭代说明

V2相比V1新增以下内容（均响应用户实际需求）：

1. **新增平台适配维度**（V1缺失）：支持B站/抖音/视频号/小红书/YouTube/TikTok/Reddit多平台标签
2. **新增人性成长深层维度**（V1的L0_MINDSET过于粗糙）：新增L1_HUMAN_GROWTH专用内容轴
3. **扩展海外工具实体标签**（为二期海外数据采集做准备）
4. **新增时效性标签**（V1缺失）：支持内容生命周期管理

---

## 第一部分：内容标签体系（用于选题监控、流量分析）

### 1. 核心分层（L0-L2）

#### L0：流量赛道（Traffic Pool）
*决定内容进入哪个算法池*

| 代码 | 名称 | 判定特征（关键词/信号） | 最适合平台 |
| :--- | :--- | :--- | :--- |
| `L0_AITOOL` | AI工具实操 | 实测, 神器, 免费, ChatGPT, Prompt, 提示词 | 全平台 |
| `L0_PDV_SYS` | 生产力与系统 | 第二大脑, Notion, 工作流, n8n, 自动化, 知识库 | B站, 小红书 |
| `L0_CAREER` | 职业与副业焦虑 | 裁员, 副业, 赚钱, 自由职业, 数字游民, 转型 | 抖音, 小红书 |
| `L0_MINDSET` | 认知与心力成长 | 内耗, 拖延症, 多巴胺, 深度工作, 专注力, 情绪价值 | 小红书, B站 |
| `L0_IDENTITY` | 身份叙事Vlog | 我的一天, Day in the life, 挑战, 逆袭, 记录 | 视频号, 抖音 |
| `L0_NEWS` | AI热点资讯 | OpenAI, Sora, 融资, 发布, 监管, 马斯克 | B站, YouTube |
| `L0_HUMAN_GROWTH` | 人性成长专类 | 自我认知, 情绪管理, 习惯养成, 决策框架, 意义构建 | 小红书, B站 |

> **工作流联动说明**（见`ai-human-growth-workflow-system.md` 工作流2）：
> 采集潜力内容时，L0代码直接参与筛选条件。`L0_HUMAN_GROWTH`为V2新增，
> 工作流2的"潜力内容判定标准"需同步更新，将`L0_HUMAN_GROWTH`加入命中条件。

#### L1：内容轴（Content Angle）
*决定内容的核心价值主张*

##### 通用L1（V1继承）

| 代码 | 名称 | 典型Hook（前3秒话术） |
| :--- | :--- | :--- |
| `L1_DEMO` | 功能演示 | "这个功能绝了"、"看好了我只演示一次" |
| `L1_TUTORIAL` | 保姆教程 | "手把手教你"、"保姆级教程"、"一步都不许少" |
| `L1_WORKFLOW` | 工作流揭秘 | "我是如何用AI把工时缩短80%"、"我的AI工作流" |
| `L1_COMPARISON` | 横评/避坑 | "千万别买"、"ChatGPT和Claude到底选哪个" |
| `L1_MYTHBUST` | 反共识/辟谣 | "别再傻傻学Python了"、"AI不会淘汰人" |
| `L1_SYSTEM` | 体系搭建 | "搭建你的第二大脑"、"构建终身知识体系" |
| `L1_PROOF` | 结果证明 | "我是怎么用AI月入过万的"、"0基础逆袭" |
| `L1_ANXIETY` | 焦虑营销 | "再不学就被淘汰了"、"同龄人已经用AI…" |
| `L1_OPINION` | 热点观点 | "关于刚刚发布的Sora，我有几句真话" |

##### V2新增：L1_HUMAN_GROWTH（人性成长专用内容轴）

| 代码 | 名称 | 典型Hook | 改编友好度 |
| :--- | :--- | :--- | :--- |
| `L1_SELF_AWARENESS` | 自我认知 | "你不是懒，你只是…" | ⭐⭐⭐⭐ |
| `L1_EMOTION_MGMT` | 情绪管理 | "内耗的本质是…" | ⭐⭐⭐⭐⭐ |
| `L1_HABIT_STACK` | 习惯堆叠 | "用AI养成了这个习惯…" | ⭐⭐⭐⭐⭐ |
| `L1_DECISION` | 决策框架 | "我用这个框架做了…决定" | ⭐⭐⭐ |
| `L1_MEANING` | 意义构建 | "AI时代，什么还值得做？" | ⭐⭐⭐ |
| `L1_SOCIAL` | 社会关系 | "AI让我重新理解了人际关系" | ⭐⭐⭐⭐ |

> **工作流联动说明**（见`ai-human-growth-workflow-system.md` 工作流4）：
> L1_HUMAN_GROWTH的"改编友好度"评级直接用于工作流4的"改编策略选择"，
> 评级≥4星的L1代码优先进入改编候选池。

#### L2：叙事模板（Narrative Template）
*选题监控的灵魂，决定内容的"骨架"*

| 代码 | 名称 | 识别特征（结构/视觉） | 小红书 | 抖音 | B站 | 视频号 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `L2_BEFORE_AFTER` | 前后对比 | 分屏对比（左旧右新）；标题含"之前vs现在" | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐ |
| `L2_SECRET` | 秘密武器/内幕 | 标题含"私藏"、"内部"、"不告诉别人"、"白嫖" | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐ |
| `L2_STEP_BY_STEP` | 分步教学 | 屏幕录制+红色圆圈/箭头；强调"第一步、第二步" | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ |
| `L2_TIER_LIST` | 排行榜单 | 视频内含S/A/B/C级排名；标题含"Top X" | ⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐ |
| `L2_CHALLENGE` | 挑战实验 | "7天用AI…"、"30天不花钱…" | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐ |
| `L2_POV` | 视角共鸣 | "POV：你刚发现XXX"、"当你第一次用…" | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐ |
| `L2_MYTHBUST` | 反直觉/辟谣 | "别再学…"、"X是智商税" | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐ |
| `L2_CHECKLIST` | 清单体 | "5个必备工具"、"3个设置一定要关掉" | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ |
| `L2_DAY_IN_LIFE` | 沉浸式Vlog | 时间戳叙事（9:00起床…）；第一视角 | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐ |
| `L2_CONTRAST` | 新旧方式对比 | 左边手写/加班，右边AI一键生成 | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐ |
| `L2_HOT_TAKE` | 热点降温 | "新模型很强，但这3类人别用" | ⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐ |
| `L2_REPLY` | 评论区定制 | "应粉丝要求"、"有人问我就出一期" | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐ |
| `L2_PROMPT_STACK` | 提示词堆叠/工程 | 展示长篇Prompt、Chain of Thought | ⭐⭐⭐⭐⭐ | ⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐ |
| `L2_AI_DIALOGUE` | AI角色扮演/对话流 | 模拟与AI对话（如"我让GPT扮演老板"） | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐ |
| `L2_TOOL_CHAIN` | 工具串联演示 | 展示A工具输出作为B工具输入的完整链条 | ⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ |
| `L2_ERROR_FIX` | Debug/排错实录 | 记录AI报错/胡编乱造及修正过程 | ⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐ |
| `L2_USE_CASE` | 垂直场景深挖 | 针对单一场景极致演示（如"只用AI写周报"） | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ |

> **工作流联动说明**（见`ai-human-growth-workflow-system.md` 工作流6）：
> 本表中各L2模板的"平台适配度"（⭐评级）直接用于工作流6的"适配规则库"，
> 工作流6跨平台改编时，优先选择目标平台⭐≥4的L2模板。
> **若本表⭐评级有更新，必须同步更新工作流6的适配规则库。**

---

### 2. 实体标签（Entity Tags）V2

```json
{
  "llm_models": [
    "ChatGPT", "Claude", "Gemini", "DeepSeek", "Grok", "Qwen", "Llama",
    "Perplexity", "Mistral", "Kimi", "智谱GLM", "文心一言"
  ],
  "image_tools": [
    "Midjourney", "Stable Diffusion", "DALL-E", "Leonardo", "Fooocus", "即梦", "通义万相"
  ],
  "video_tools": [
    "Runway", "Pika", "Sora", "Kling", "HeyGen", "Luma", "可灵", "即创"
  ],
  "office_ai": [
    "Notion AI", "Copilot", "Gamma", "Tome", "WPS AI", "飞书AI", "钉钉AI"
  ],
  "automation": [
    "n8n", "Zapier", "Make", "Coze", "Dify", "Flowise", "扣子", "FastGPT"
  ],
  "overseas_tools": [
    "Cursor", "v0.dev", "Lovable", "Claude Code", "Windsurf", "Manus", "Perplexity"
  ],
  "concepts": [
    "第二大脑", "知识管理", "多巴胺", "内耗", "心流", "数字极简",
    "Prompt工程", "RAG", "Agent", "微调", "上下文工程", "AI工作流"
  ],
  "persona_cn": [
    "打工人", "大学生", "宝妈", "程序员", "自由职业者", "ADHD", "自媒体人", "中小企业主"
  ],
  "persona_overseas": [
    "indie hacker", "solopreneur", "digital nomad", "bootstrapper", "maker", "founder"
  ]
}
```

> **工作流联动说明**（见`ai-human-growth-workflow-system.md` 工作流3）：
> 实体标签直接参与工作流3"内容特征提取"中的"实体识别"步骤。
> **若本JSON有新增工具/概念，工作流3的实体识别提示词必须同步更新。**

---

### 3. 表现层标签（Presentation Tags）V2

#### 3.1 格式标签

| 维度 | 标签值 | 平台倾向 |
| :--- | :--- | :--- |
| **Formats 格式** | `face_talk` 口播 | 抖音, 视频号 |
| | `screen_record` 录屏 | B站, 小红书 |
| | `vlog` 跟拍 | 视频号, 抖音 |
| | `slides` PPT | B站, 小红书 |
| | `digital_human` 数字人 | 抖音（慎用） |
| | `stock_broll` 素材混剪 | 抖音, TikTok |
| | `split_screen` 分屏 | 全平台 |
| | `text_overlay` 大字报 | 小红书, 抖音 |
| **Hook_Type 钩子类型** | `result_first` 结果前置 | 抖音, 小红书 |
| | `question` 提问 | 全平台 |
| | `statement` 断言 | B站, 小红书 |
| | `controversy` 冲突 | 抖音, Reddit |
| | `fear` 恐惧/焦虑 | 抖音, 小红书 |
| | `curiosity` 好奇缺口 | 全平台 |
| **Duration 时长** | `<15s` | TikTok, 抖音 |
| | `15-30s` | 抖音, 视频号 |
| | `30-60s` | 全平台 |
| | `1-3min` | B站, 小红书 |
| | `3min+` | B站, YouTube |

#### 3.2 V2新增：平台适配标签

| 字段 | 说明 | 值范围 | 用途 |
|-----|------|-------|------|
| `platform_origin` | 内容首发平台 | `douyin`/`xiaohongshu`/`bilibili`/`shipinhao`/`youtube`/`tiktok`/`reddit` | 判断改编方向 |
| `cross_post_easy` | 跨平台改编难度 | `low`/`medium`/`high` | 工作流6决策依据 |
| `format_adapt_need` | 跨平台格式调整需求 | `none`/`add_subtitle`/`change_cover`/`rerecord_hook`/`full_remake` | 工作流6执行清单 |

> **工作流联动说明**（见`ai-human-growth-workflow-system.md` 工作流6）：
> `cross_post_easy`和`format_adapt_need`是工作流6的核心决策字段。
> **若本节的"值范围"有变更，工作流6的判断逻辑必须同步更新。**

---

### 4. 变现路径标签（Monetization Path Tags）

#### 4.1 前端引流钩子（Front-end Hook）

| 代码 | 名称 | 识别特征（文案/画面） |
| :--- | :--- | :--- |
| `M_FREE_RES` | 送资料/提示词 | "评论区扣1领取提示词"、"置顶有惊喜" |
| `M_LOW_TICKET` | 低价引流品 | "9.9元体验课"、"一杯奶茶钱" |
| `M_GUIDE_PRIVATE` | 引导私域 | "进群领资料"、"加微领取"、"看主页" |
| `M_LIVE_PREVIEW` | 直播预告 | "今晚X点直播间拆解"、"预约直播" |
| `M_TRIAL_APP` | App/小程序试用 | "点击下方链接试用"、"立即体验" |
| `M_BRAND_SHOW` | 品牌展示 | 仅展示Logo/产品，无明显销售话术 |

#### 4.2 后端交付形态（Back-end Delivery）

| 代码 | 名称 | 典型产品形态 |
| :--- | :--- | :--- |
| `B_DIGITAL_PROD` | 数字产品 | 提示词库、电子书、Notion模板、AI绘画模型 |
| `B_ONLINE_COURSE` | 线上课程 | 录播课、训练营、陪跑班 |
| `B_CONSULTING` | 咨询服务 | 1v1咨询、企业内训、工作流搭建服务 |
| `B_COMMUNITY` | 付费社群 | 知识星球、付费微信群、Discord社区 |
| `B_SAAS_AFF` | SaaS分销 | 推广Cursor, Grammarly, Jasper等工具赚佣金 |
| `B_ECOMMERCE` | 电商带货 | 售卖键盘、显示器、AI鼠标等硬件 |

---

### 5. V2新增：时效性标签（Timeliness Tags）

| 字段 | 说明 | 值范围 | 判定规则 |
|-----|------|-------|---------|
| `trend_lifecycle` | 趋势生命周期阶段 | `rising`/`peak`/`fading`/`evergreen` | 基于发布后7天互动增速判断 |
| `tool_deprecation_risk` | 工具过时风险 | `low`/`medium`/`high` | 实体标签中的工具是否已停服/被替代 |
| `seasonal_fit` | 季节性适配 | `none`/`back_to_school`/`year_end`/`tax_season`/`spring_festival` | 手动标记 |
| `content_expire_date` | 内容有效期 | YYYY-MM-DD 或 `never` | 工具教程类：工具更新即失效；观点类：never |

> **工作流联动说明**（见`ai-human-growth-workflow-system.md` 工作流2）：
> `trend_lifecycle` = `fading` 的内容，工作流2应自动降低其"潜力内容"评分，
> 避免改编已过气的内容。**若本节判定规则有更新，工作流2的评分公式必须同步。**

---

## 第二部分：账号标签体系（用于对标分析、孵化参考）

### 1. 基础画像（Profile Metadata）

| 字段 | 说明 | 数据来源 |
| :--- | :--- | :--- |
| `avatar_style` | 出镜风格 | `real_person`/`digital_human`/`no_face_voice`/`cartoon_ip` |
| `bio_keywords` | 简介关键词 | 提取简介中的高频词 |
| `update_freq` | 更新频率 | 条/天（计算得出） |
| `avg_duration` | 平均时长 | 最近30条的平均时长（秒） |
| `platform_primary` | 主阵地平台 | `douyin`/`xiaohongshu`/`bilibili`/`shipinhao`（如有跨平台） |

### 2. 内容DNA（Content DNA）

| 字段 | 说明 | 示例 |
| :--- | :--- | :--- |
| `L0_Dominance` | L0主导分布 | `{"L0_AITOOL": 60%, "L0_HUMAN_GROWTH": 25%, "L0_CAREER": 15%}` |
| `L2_Arsenal` | 常用模板库 | `{"L2_STEP_BY_STEP": 40%, "L2_SECRET": 30%, "L2_CHECKLIST": 20%}` |
| `Hook_Signature` | 标志性Hook | "今天给大家揭秘一个…", "别再傻傻…" |
| `Entity_Loyalty` | 常驻实体 | `["ChatGPT", "Notion AI"]` |
| `Platform_Dist` | 跨平台分布 | `{"douyin": 60%, "xiaohongshu": 30%, "bilibili": 10%}`（V2新增） |

### 3. 运营与商业标签

#### 3.1 商业成熟度

| 代码 | 名称 | 判定标准 |
| :--- | :--- | :--- |
| `BIZ_SEED` | 种子期 | 无明确变现痕迹，纯内容积累 |
| `BIZ_VALIDATED` | 验证期 | 出现稳定的`M_FREE_RES`或`M_LOW_TICKET` |
| `BIZ_SCALING` | 扩张期 | 高频使用`M_GUIDE_PRIVATE`，有明确课程或社群产品 |
| `BIZ_MATURITY` | 成熟期 | 多元化变现组合（课程+咨询+SaaS分销） |

#### 3.2 核心变现模式

| 代码 | 名称 | 典型特征 |
| :--- | :--- | :--- |
| `MODEL_EDU` | 知识付费型 | 核心产品为`B_ONLINE_COURSE` |
| `MODEL_TOOL` | 工具分销型 | 核心收入为`B_SAAS_AFF` |
| `MODEL_SERVICE` | 服务型 | 核心收入为`B_CONSULTING` |
| `MODEL_IP` | IP流量型 | 核心收入为广告+直播 |
| `MODEL_ECOM` | 电商型 | 内容与硬件强相关 |

#### 3.3 流量-变现效率

| 指标 | 计算逻辑 | 意义 |
| :--- | :--- | :--- |
| `Conversion_Intent_Score` | 含有`M_*`标签的视频占比 | 商业化激进程度 |
| `Path_Consistency` | 前端钩子与后端产品的一致性 | 一致性越高转化率越高 |

---

## 第三部分：标签体系 × 工作流 联动路由表

> **本表是强制联动机制的核心。每次更新本标签体系文档时，必须检查本表所列的工作流文档对应章节是否需要同步更新。**

| 本文件章节 | 影响的工作流 | 工作流文档位置 | 联动触发条件 |
|-----------|------------|--------------|------------|
| L0新增`L0_HUMAN_GROWTH` | 工作流2：潜力内容扫描 | `ai-human-growth-workflow-system.md` W2筛选条件 | L0代码变更 |
| L1新增`L1_HUMAN_GROWTH` | 工作流4：潜力内容改编 | `ai-human-growth-workflow-system.md` W4改编策略 | L1代码变更 |
| L2平台适配度⭐评级 | 工作流6：跨平台适配改写 | `ai-human-growth-workflow-system.md` W6适配规则库 | ⭐评级变更 |
| 实体标签JSON新增工具 | 工作流3：内容特征提取 | `ai-human-growth-workflow-system.md` W3实体识别 | JSON内容变更 |
| 表现层`cross_post_easy`值范围 | 工作流6：跨平台适配改写 | `ai-human-growth-workflow-system.md` W6决策逻辑 | 值范围变更 |
| 时效性标签判定规则 | 工作流2：潜力内容扫描 | `ai-human-growth-workflow-system.md` W2评分公式 | 判定规则变更 |

**更新操作规范：**

1. 每次修改本文件任意章节后，检查"联动路由表"，找到受影响的工作流章节
2. 在工作流文档的对应位置添加"（已过期，请核对标签体系V2）"标记
3. 同步更新工作流文档，使其与标签体系保持一致
4. 在两个文档的头部`最后更新`字段记录更新日期

---

## 附录A：数据库落地表结构 V2

> 基于V1的SQL结构，新增V2字段

```sql
-- 视频事实表 V2
CREATE TABLE video_fact (
    id BIGSERIAL PRIMARY KEY,
    platform VARCHAR(20) NOT NULL,
    raw_video_id VARCHAR(100) UNIQUE NOT NULL,
    account_id VARCHAR(100) NOT NULL,
    title TEXT,
    description TEXT,
    tags_raw JSONB,
    duration INT,
    publish_time TIMESTAMPTZ,

    -- 核心标签（V1继承）
    l0_code VARCHAR(20),
    l1_code VARCHAR(20),
    l2_primary VARCHAR(20),
    l2_secondary VARCHAR(20),
    hook_type VARCHAR(20),
    formats JSONB,
    entities JSONB,

    -- V2新增：平台适配
    platform_origin VARCHAR(20),
    cross_post_easy VARCHAR(10),
    format_adapt_need VARCHAR(50),

    -- V2新增：时效性
    trend_lifecycle VARCHAR(20),
    tool_deprecation_risk VARCHAR(10),
    seasonal_fit VARCHAR(30),
    content_expire_date DATE,

    -- 变现标签（V1继承）
    monetization_frontend VARCHAR(20)[],
    monetization_backend VARCHAR(20),

    -- 数据指标
    view_count BIGINT,
    like_count BIGINT,
    comment_count BIGINT,
    share_count BIGINT,
    save_count BIGINT,
    snapshot_time TIMESTAMPTZ,

    -- V2新增：内容质量信号
    save_like_ratio DECIMAL(3,2),  -- 收藏/点赞比，高说明实用价值大
    comment_sentiment VARCHAR(20)   -- 评论情感：positive/neutral/negative/question
);

-- 账号维度表 V2
CREATE TABLE account_dim (
    account_id VARCHAR(100) PRIMARY KEY,
    platform VARCHAR(20),
    handle VARCHAR(100),
    bio TEXT,
    avatar_style VARCHAR(20),
    platform_primary VARCHAR(20),  -- V2新增

    -- 聚合数据
    l0_mix JSONB,
    l2_arsenal JSONB,
    hook_signature TEXT,
    avg_duration INT,
    update_freq DECIMAL(5,2),

    -- V2新增：跨平台分布
    platform_dist JSONB,

    -- 商业标签
    business_maturity VARCHAR(20),
    core_biz_model VARCHAR(20),
    monetization_consistency_score DECIMAL(3,2),
    last_updated TIMESTAMPTZ DEFAULT NOW()
);
```

---

## 附录B：标签打标操作手册

### B1 单条内容打标流程

```
输入：内容URL 或 内容截图/文案
↓
Step1：判断L0（看主题关键词→对照L0判定特征）
↓
Step2：判断L1（看核心价值主张→对照L1典型Hook）
↓
Step3：判断L2（看内容结构→对照L2识别特征）
↓
Step4：识别实体（扫描文案中的工具名/概念名→对照实体标签JSON）
↓
Step5：标记表现层（看视频格式→对照表现层标签）
↓
Step6：标记变现路径（看有无引流行为→对照M_*/B_*标签）
↓
Step7：V2新增→标记平台适配 + 时效性
↓
输出：完整打标结果（Markdown或JSON格式）
```

### B2 账号打标流程

```
输入：账号主页URL
↓
Step1：记录基础画像（avatar_style/bio/update_freq）
↓
Step2：对最近30条内容打标（执行B1流程×30）
↓
Step3：聚合计算L0_Dominance（统计每条内容的L0代码→计算占比）
↓
Step4：聚合计算L2_Arsenal（统计每条内容的L2代码→计算占比）
↓
Step5：提取Hook_Signature（找重复出现的前3秒话术）
↓
Step6：V2新增→计算Platform_Dist（如有跨平台）
↓
输出：账号卡片（存入对标账号标签库）
```

---

*文档结束 — 关联工作流文档：`ai-human-growth-workflow-system.md`*
