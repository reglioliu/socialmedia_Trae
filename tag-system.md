# AI + 人性成长赛道：全量标签体系

> **版本**：V2（整合版）
> **最后更新**：2025-07
> **文档说明**：本文件整合了specs目录下所有标签系统相关内容，采用结构化呈现，便于联动更新

---

## 目录
1. [标签分类体系](#1-标签分类体系)
2. [标签定义与说明](#2-标签定义与说明)
3. [标签使用规则](#3-标签使用规则)
4. [标签与工作流/Agent映射关系](#4-标签与工作流agent映射关系)

---

## 1. 标签分类体系

### 1.1 L0：流量赛道（Traffic Pool）
> **来源文件**：`specs/legacy-tag-system.md` §1.1

| 代码 | 名称 | 判定特征（关键词/信号） | 最适合平台 |
| :--- | :--- | :--- | :--- |
| `L0_AITOOL` | AI工具实操 | 实测, 神器, 免费, ChatGPT, Prompt, 提示词 | 全平台 |
| `L0_PDV_SYS` | 生产力与系统 | 第二大脑, Notion, 工作流, n8n, 自动化, 知识库 | B站, 小红书 |
| `L0_CAREER` | 职业与副业焦虑 | 裁员, 副业, 赚钱, 自由职业, 数字游民, 转型 | 抖音, 小红书 |
| `L0_MINDSET` | 认知与心力成长 | 内耗, 拖延症, 多巴胺, 深度工作, 专注力, 情绪价值 | 小红书, B站 |
| `L0_IDENTITY` | 身份叙事Vlog | 我的一天, Day in the life, 挑战, 逆袭, 记录 | 视频号, 抖音 |
| `L0_NEWS` | AI热点资讯 | OpenAI, Sora, 融资, 发布, 监管, 马斯克 | B站, YouTube |
| `L0_HUMAN_GROWTH` | 人性成长专类 | 自我认知, 情绪管理, 习惯养成, 决策框架, 意义构建 | 小红书, B站 |

---

### 1.2 L1：内容轴（Content Angle）
> **来源文件**：`specs/legacy-tag-system.md` §1.2

#### 1.2.1 通用L1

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

#### 1.2.2 L1_HUMAN_GROWTH（人性成长专用内容轴）

| 代码 | 名称 | 典型Hook | 改编友好度 |
| :--- | :--- | :--- | :--- |
| `L1_SELF_AWARENESS` | 自我认知 | "你不是懒，你只是…" | ⭐⭐⭐⭐ |
| `L1_EMOTION_MGMT` | 情绪管理 | "内耗的本质是…" | ⭐⭐⭐⭐⭐ |
| `L1_HABIT_STACK` | 习惯堆叠 | "用AI养成了这个习惯…" | ⭐⭐⭐⭐⭐ |
| `L1_DECISION` | 决策框架 | "我用这个框架做了…决定" | ⭐⭐⭐ |
| `L1_MEANING` | 意义构建 | "AI时代，什么还值得做？" | ⭐⭐⭐ |
| `L1_SOCIAL` | 社会关系 | "AI让我重新理解了人际关系" | ⭐⭐⭐⭐ |

---

### 1.3 L2：叙事模板（Narrative Template）
> **来源文件**：`specs/legacy-tag-system.md` §1.3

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

---

### 1.4 实体标签分类
> **来源文件**：`specs/legacy-tag-system.md` §2

| 类别 | 说明 | 数量 |
| :--- | :--- | :--- |
| `llm_models` | 大语言模型 | 12个 |
| `image_tools` | 图像生成工具 | 7个 |
| `video_tools` | 视频生成工具 | 8个 |
| `office_ai` | 办公AI工具 | 7个 |
| `automation` | 自动化工具 | 8个 |
| `overseas_tools` | 海外工具 | 7个 |
| `concepts` | 核心概念 | 12个 |
| `persona_cn` | 中文用户画像 | 8个 |
| `persona_overseas` | 海外用户画像 | 6个 |

---

### 1.5 表现层标签分类
> **来源文件**：`specs/legacy-tag-system.md` §3

| 维度 | 子维度数量 | 说明 |
| :--- | :--- | :--- |
| Formats 格式 | 8种 | 视频呈现形式（口播/录屏/Vlog等） |
| Hook_Type 钩子类型 | 6种 | 开头钩子类型（结果前置/提问/断言等） |
| Duration 时长 | 5档 | 视频时长分段 |
| Platform 平台适配 | 3字段 | 首发平台/改编难度/调整需求 |

---

### 1.6 变现路径标签分类
> **来源文件**：`specs/legacy-tag-system.md` §4

| 层级 | 类别 | 标签数量 |
| :--- | :--- | :--- |
| 前端引流钩子 | M_* 系列 | 6个 |
| 后端交付形态 | B_* 系列 | 6个 |

---

### 1.7 时效性标签分类
> **来源文件**：`specs/legacy-tag-system.md` §5

| 字段 | 说明 | 值范围数量 |
| :--- | :--- | :--- |
| `trend_lifecycle` | 趋势生命周期阶段 | 4个 |
| `tool_deprecation_risk` | 工具过时风险 | 3个 |
| `seasonal_fit` | 季节性适配 | 5个 |
| `content_expire_date` | 内容有效期 | 动态日期 |

---

### 1.8 账号标签体系分类
> **来源文件**：`specs/legacy-tag-system.md` §6

| 层级 | 子类别 | 字段数量 |
| :--- | :--- | :--- |
| 基础画像 | Profile Metadata | 5个 |
| 内容DNA | Content DNA | 5个 |
| 运营与商业标签 | 商业成熟度 | 4个阶段 |
| | 核心变现模式 | 5种模式 |
| | 流量-变现效率 | 2个指标 |

---

## 2. 标签定义与说明

### 2.1 实体标签完整定义
> **来源文件**：`specs/legacy-tag-system.md` §2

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

---

### 2.2 变现路径标签定义
> **来源文件**：`specs/legacy-tag-system.md` §4

#### 2.2.1 前端引流钩子（Front-end Hook）

| 代码 | 名称 | 识别特征 |
| :--- | :--- | :--- |
| `M_FREE_RES` | 送资料/提示词 | "评论区扣1领取提示词"、"置顶有惊喜" |
| `M_LOW_TICKET` | 低价引流品 | "9.9元体验课"、"一杯奶茶钱" |
| `M_GUIDE_PRIVATE` | 引导私域 | "进群领资料"、"加微领取"、"看主页" |
| `M_LIVE_PREVIEW` | 直播预告 | "今晚X点直播间拆解"、"预约直播" |
| `M_TRIAL_APP` | App/小程序试用 | "点击下方链接试用"、"立即体验" |
| `M_BRAND_SHOW` | 品牌展示 | 仅展示Logo/产品，无明显销售话术 |

#### 2.2.2 后端交付形态（Back-end Delivery）

| 代码 | 名称 | 典型产品形态 |
| :--- | :--- | :--- |
| `B_DIGITAL_PROD` | 数字产品 | 提示词库、电子书、Notion模板、AI绘画模型 |
| `B_ONLINE_COURSE` | 线上课程 | 录播课、训练营、陪跑班 |
| `B_CONSULTING` | 咨询服务 | 1v1咨询、企业内训、工作流搭建服务 |
| `B_COMMUNITY` | 付费社群 | 知识星球、付费微信群、Discord社区 |
| `B_SAAS_AFF` | SaaS分销 | 推广Cursor, Grammarly, Jasper等工具赚佣金 |
| `B_ECOMMERCE` | 电商带货 | 售卖键盘、显示器、AI鼠标等硬件 |

---

### 2.3 时效性标签定义
> **来源文件**：`specs/legacy-tag-system.md` §5

| 字段 | 说明 | 值范围 | 判定规则 |
|-----|------|-------|---------|
| `trend_lifecycle` | 趋势生命周期阶段 | `rising`/`peak`/`fading`/`evergreen` | 基于发布后7天互动增速判断 |
| `tool_deprecation_risk` | 工具过时风险 | `low`/`medium`/`high` | 实体标签中的工具是否已停服/被替代 |
| `seasonal_fit` | 季节性适配 | `none`/`back_to_school`/`year_end`/`tax_season`/`spring_festival` | 手动标记 |
| `content_expire_date` | 内容有效期 | YYYY-MM-DD 或 `never` | 工具教程类：工具更新即失效；观点类：never |

---

### 2.4 平台适配标签定义
> **来源文件**：`specs/legacy-tag-system.md` §3.2

| 字段 | 说明 | 值范围 | 用途 |
|-----|------|-------|------|
| `platform_origin` | 内容首发平台 | `douyin`/`xiaohongshu`/`bilibili`/`shipinhao`/`youtube`/`tiktok`/`reddit` | 判断改编方向 |
| `cross_post_easy` | 跨平台改编难度 | `low`/`medium`/`high` | 工作流6决策依据 |
| `format_adapt_need` | 跨平台格式调整需求 | `none`/`add_subtitle`/`change_cover`/`rerecord_hook`/`full_remake` | 工作流6执行清单 |

---

## 3. 标签使用规则

### 3.1 单条内容打标流程
> **来源文件**：`specs/legacy-tag-system.md` 附录B1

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
Step7：标记平台适配 + 时效性
↓
输出：完整打标结果（Markdown或JSON格式）
```

---

### 3.2 账号打标流程
> **来源文件**：`specs/legacy-tag-system.md` 附录B2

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
Step6：计算Platform_Dist（如有跨平台）
↓
输出：账号卡片（存入对标账号标签库）
```

---

### 3.3 标签更新同步规范
> **来源文件**：`specs/legacy-tag-system.md` §第三部分

**更新操作规范：**
1. 每次修改本文件任意章节后，检查"联动路由表"，找到受影响的工作流章节
2. 在工作流文档的对应位置添加"（已过期，请核对标签体系V2）"标记
3. 同步更新工作流文档，使其与标签体系保持一致
4. 在两个文档的头部`最后更新`字段记录更新日期

---

## 4. 标签与工作流/Agent映射关系

### 4.1 标签 × 工作流 联动路由表
> **来源文件**：`specs/legacy-tag-system.md` §第三部分

| 标签章节 | 影响的工作流 | 工作流文档位置 | 联动触发条件 |
|---------|------------|--------------|------------|
| L0代码变更 | W2：潜力内容扫描 | `ai-human-growth-workflow-system.md` W2筛选条件 | L0代码新增/删除/修改 |
| L1_HUMAN_GROWTH改编友好度 | W4：潜力内容改编 | `ai-human-growth-workflow-system.md` W4改编策略 | L1代码变更/星级调整 |
| L2平台适配度⭐评级 | W6：跨平台适配改写 | `ai-human-growth-workflow-system.md` W6适配规则库 | ⭐评级变更 |
| 实体标签JSON新增工具 | W3：内容特征提取 | `ai-human-growth-workflow-system.md` W3实体识别 | JSON内容变更 |
| 表现层cross_post_easy值范围 | W6：跨平台适配改写 | `ai-human-growth-workflow-system.md` W6决策逻辑 | 值范围变更 |
| 时效性标签判定规则 | W2：潜力内容扫描 | `ai-human-growth-workflow-system.md` W2评分公式 | 判定规则变更 |

---

### 4.2 完整标签-工作流依赖链
> **来源文件**：`specs/legacy-system-implementation-overview.md` §第一层级

```
标签体系V2
    ↓ 被引用
    ├─→ 工作流体系
    │       ↓ 被引用
    │       ├─→ W1 竞争对手扫描 ← 账号打标流程
    │       ├─→ W2 潜力内容扫描 ← 引用L0/L2/时效性标签
    │       ├─→ W3 内容特征提取 ← 引用实体标签JSON + Hook类型
    │       ├─→ W4/W5 内容改编 ← 引用L1改编友好度 + L2⭐评级
    │       ├─→ W6 跨平台适配 ← 引用cross_post_easy + format_adapt_need
    │       ├─→ W7 多平台发布排期
    │       └─→ W8 数据归因分析 ← 引用所有标签做归因
    │
    └─→ Notion知识库结构
            ↓ 被引用
            └─→ 6个Database字段设计（所有标签枚举值）

联动同步日志
    ↑ 监控变化
    ├─→ 监控标签体系V2的变化
    └─→ 监控工作流体系的变化
```

---

### 4.3 标签变更 → 工作流同步矩阵
> **来源文件**：`specs/legacy-system-implementation-overview.md` §强制联动约束

| 标签变更章节 | 影响的工作流 | 需同步文档位置 |
|-------------|------------|--------------|
| L0代码新增/变更 | W1, W2 | W1 Step2筛选条件、W2监控来源 |
| L1_HUMAN_GROWTH改编友好度 | W4 | W4策略选择优先级 |
| L2表格⭐评级变更 | W2, W4, W6 | W2平台适配度计算、W4/W6最适合模板 |
| 实体标签JSON新增 | W3 | W3 Step6识别词库 |
| Hook_Type值范围变更 | W3, W4 | W3 Step2、W4提示词模板 |
| cross_post_easy值范围 | W6 | W6判定规则表格 |
| format_adapt_need值范围 | W6 | W6执行清单 |
| 时效性标签判定规则 | W2 | W2时效性过滤逻辑 |
| 附录B2打标流程变更 | W1 | W1 Step3打标流程 |

---

### 4.4 Agent与标签交互映射
> **来源文件**：`specs/legacy-archive/ai-human-growth-orchestration-architecture.md` §三

| 工作流 | 涉及Agent | 使用的标签类别 |
|-------|----------|--------------|
| W1：竞争对手扫描 | 关键词搜索Agent、筛选判定Agent、账号打标Agent | 账号标签体系全套 |
| W2：潜力内容扫描 | 内容扫描Agent、潜力判定Agent | L0、L2、时效性标签 |
| W3：内容特征提取 | 多并行提取Agent | 实体标签、Hook类型、L0/L1/L2 |
| W4：潜力内容改编 | 内容生成Agent、审核反馈Agent | L1改编友好度、L2⭐评级 |
| W5：大V内容改编 | 改编生成Agent、引用规范检查Agent | 全量内容标签 |
| W6：跨平台适配改写 | 平台适配Agent | cross_post_easy、format_adapt_need |
| W7：多平台发布排期 | 排期生成Agent | 平台标签 |
| W8：跨平台数据归因 | 数据分析Agent | 全量标签做归因分析 |

---

### 4.5 编排层技术栈支持
> **来源文件**：`specs/legacy-archive/ai-human-growth-orchestration-architecture.md` §二

| Trae 能力 | 在标签系统中的用途 |
|----------|------------------|
| **项目（Project）** | 每个 W 工作流对应一个项目，存储标签上下文、文件、待办 |
| **待办事项（Todo）** | 每个工作流节点拆成任务，分配给 AI 或人类执行打标 |
| **自动化（Automation）** | 定时触发打标、状态变更触发标签更新 |
| **Notion 集成** | 对标账号库、标签体系文档、内容分析库的存储后端 |
| **Workflow 工具** | 多智能体并行打标（如 W3 可并行处理多条内容） |

---

## 附录：数据库落地表结构参考
> **来源文件**：`specs/legacy-tag-system.md` 附录A

### 视频事实表核心标签字段
```
- l0_code: L0流量赛道代码
- l1_code: L1内容轴代码  
- l2_primary: 主L2模板
- l2_secondary: 次L2模板
- hook_type: 钩子类型
- formats: 表现层格式（JSONB）
- entities: 实体标签（JSONB）
- platform_origin: 首发平台
- cross_post_easy: 跨平台难度
- format_adapt_need: 调整需求
- trend_lifecycle: 趋势生命周期
- monetization_frontend: 前端变现标签数组
- monetization_backend: 后端变现标签
```

---

*文档结束 - 关联工作流文档：`ai-human-growth-workflow-system.md`*
