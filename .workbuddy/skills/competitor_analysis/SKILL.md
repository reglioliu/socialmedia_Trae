# competitor_analysis - 竞对账号分析技能

## 技能描述

针对抖音/B站/视频号等自媒体平台，对竞对账号进行批量分析评估，提取热门选题。支持两种模式：
- **半自动化开局**：人工收集初始账号，不需要爬虫就能快速进入生产状态
- **全自动化监控**：Agent自动生成关键词 → WebSearch发现内容 → 提取竞对 → 用户确认后定时采集 → PostgreSQL存储，每2小时自动更新

## 核心能力

### 基础能力
1. **批量账号分析**：对竞对账号进行多维度评估（粉丝量级、更新频率、互动率、内容可模仿性）
2. **爆款选题提取**：从竞对的低粉爆文中提取热门选题方向，直接接入内容流水线选题模块
3. **运营策略分析**：分析竞对的互动指引、封面标题套路、变现路径
4. **增量式积累**：支持逐步新增账号，从小规模开始，逐步扩大数据规模

### 自动化能力（新增）
5. **自动关键词生成**：用户提供赛道，Agent自动生成10-15个多维度搜索关键词
6. **自动竞对发现**：通过WebSearch/MCP搜索30日内高互动内容，从中提取竞对账号
7. **定时爬虫更新**：集成bibigpt采集脚本，每2小时自动更新监控账号运营数据
8. **PostgreSQL存储**：完整的历史数据存储，支持粉丝增长趋势分析

## 输入格式

### CSV输入示例

```csv
platform,account_name,fans_count,avg_interaction,recent_titles
抖音,AI成长说,52000,1200,"AI如何改变思维, 用AI提升学习效率, ..."
B站,成长AI社,88000,2500,"3个AI技巧改变你的一天, ..."
```

### JSON输入示例

```json
[
  {
    "platform": "抖音",
    "account_name": "AI成长说",
    "fans_count": 52000,
    "avg_interaction": 1200,
    "update_frequency_per_week": 3,
    "recent_posts": [
      {
        "title": "AI如何改变你的思维方式",
        "likes": 15000,
        "comments": 320,
        "is_hot": true
      }
    ]
  }
]
```

## 输出

- Markdown格式分析报告，包含打分排名和核心发现
- JSON格式结构化数据，可供后续处理
- 提取出的热门选题列表，可以直接导入选题模块

## 依赖

- 依赖项目根目录 `scripts/utils/llm_client.py` 提供LLM客户端
- 依赖现有内容流水线选题生成模块做差异化改写

## 全自动化工作流

```
用户提供赛道 
    ↓
Agent自动生成多维度搜索关键词 
    ↓
WebSearch/MCP搜索每个关键词，筛选30日内内容
    ↓
过滤出点赞/转发/评论/收藏达标的高互动内容
    ↓
从内容中识别出竞对账号，推荐给用户
    ↓
用户确认要监控的账号
    ↓
添加到PostgreSQL监控列表
    ↓
定时任务每2小时调用bibigpt采集脚本更新数据
    ↓
数据存入PostgreSQL，支持增长分析
```

## 命令行用法

### 自动发现竞对
```bash
python main.py discover "AI+人性成长" [抖音,bilibili,视频号]
```
输出：发现结果JSON + 关键词列表

### 添加账号到监控
```bash
python main.py crawl add --platform 抖音 --name "账号名" --url "https://..." --fans 52000
```

### 手动触发全量更新
```bash
python main.py crawl update-all
```

### 计划更新（只更新到期的，配合crontab使用）
```bash
python main.py crawl update-scheduled
```
建议配置crontab每2小时运行一次

### 原有半自动化命令不变
```bash
python main.py analyze ./data/example_candidates.csv
python main.py extract-topics ./output/reports/xxx_competitor_data.json 20
```

## 依赖

- 依赖项目根目录 `scripts/utils/llm_client.py` 提供LLM客户端
- 依赖现有内容流水线选题生成模块做差异化改写
- **新增依赖**: `psycopg2-binary` (PostgreSQL客户端)
- **爬虫**: 需要安装配置 `bibigpt` 采集脚本到 `scripts/bibigpt/crawl.py`
- **数据库**: 需要PostgreSQL 12+，连接配置在 `configs/postgres.json`

## 数据库表结构

| 表名 | 说明 |
|------|------|
| `competitor_accounts` | 竞对账号基本信息 |
| `competitor_metrics` | 每次采集的运营数据快照 |
| `competitor_contents` | 单条内容数据（点赞/评论等） |

## 作者

高级项目经理

## 版本

v2.0 - 2026-06-27 - 新增全自动化发现+定时采集+PostgreSQL存储
v1.0 - 2026-06-27 - 初始版本（半自动化人机协同）
