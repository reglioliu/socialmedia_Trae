#!/usr/bin/env python3
"""
竞对账号分析技能 - 主入口
支持命令行调用：
  python main.py analyze <input_file>     分析竞对账号，输出报告
  python main.py extract-topics <input_json> --top N  提取热门选题
  python main.py discover <niche> [platforms]  自动发现竞对账号
  python main.py crawl update-all     更新所有监控账号数据
  python main.py crawl add --platform 抖音 --name xxx --url https://...
"""

import json
import sys
import csv
from pathlib import Path
from datetime import datetime

# 导入LLM客户端
sys.path.append(str(Path(__file__).parent.parent.parent.parent / "scripts" / "utils"))
from llm_client import get_llm_client

from competitor_analyzer import CompetitorAnalyzer
from topic_extractor import TopicExtractor
from auto_discover import AutoDiscover
from crawler_scheduler import CrawlerScheduler
from pg_storage import CompetitorPGStorage

def load_candidates_from_csv(csv_path):
    """从CSV加载候选账号列表"""
    candidates = []
    with open(csv_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            # 转换数值类型
            if 'fans_count' in row and row['fans_count']:
                row['fans_count'] = int(row['fans_count'])
            if 'avg_interaction' in row and row['avg_interaction']:
                row['avg_interaction'] = float(row['avg_interaction'])
            candidates.append(row)
    return candidates

def load_candidates_from_json(json_path):
    """从JSON加载候选账号列表"""
    with open(json_path, 'r', encoding='utf-8') as f:
        return json.load(f)

def main():
    if len(sys.argv) < 2:
        print("""
🤖 竞对账号分析技能

用法:
  # 半自动化模式（原有人工收集输入）
  python main.py analyze <input_file>     分析竞对账号，输出报告
  python main.py extract-topics <input_json> [top_n]  提取热门选题

  # 全自动化模式
  python main.py discover <赛道名称> [平台列表]  自动发现竞对账号
  示例: python main.py discover "AI+人性成长" 抖音,bilibili,视频号

  # 爬虫调度（采集并保存到PostgreSQL）
  python main.py crawl update-all         更新所有监控账号数据
  python main.py crawl update-scheduled  只更新到期需要更新的账号（每2小时）
  python main.py crawl add --platform <平台> --name <账号名> --url <URL> [--fans <初始粉丝>]
  示例: python main.py crawl add --platform 抖音 --name "AI成长说" --url "https://..." --fans 52000

输入支持: .csv 或 .json 格式
""")
        return

    command = sys.argv[1]
    input_path = sys.argv[2] if len(sys.argv) > 2 else None

    if not input_path or not Path(input_path).exists():
        print(f"❌ 文件不存在: {input_path}")
        return

    # 初始化分析器
    llm = get_llm_client()
    analyzer = CompetitorAnalyzer(llm)
    extractor = TopicExtractor(llm)

    if command == "analyze":
        # 根据扩展名加载
        ext = Path(input_path).suffix.lower()
        if ext == '.csv':
            candidates = load_candidates_from_csv(input_path)
        elif ext == '.json':
            candidates = load_candidates_from_json(input_path)
        else:
            print(f"❌ 不支持的文件格式: {ext}，仅支持 .csv 或 .json")
            return

        print(f"📊 加载了 {len(candidates)} 个候选账号，开始分析...")
        
        # 批量分析
        analyzed = analyzer.batch_analyze(candidates)
        
        # 生成报告
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_dir = Path(__file__).parent.parent.parent.parent / "output" / "reports"
        output_dir.mkdir(parents=True, exist_ok=True)
        
        report_path = output_dir / f"{timestamp}_competitor_analysis.md"
        json_path = output_dir / f"{timestamp}_competitor_data.json"
        
        # 保存JSON数据
        with open(json_path, 'w', encoding='utf-8') as f:
            json.dump(analyzed, f, ensure_ascii=False, indent=2)
        
        # 生成Markdown报告
        report = analyzer.generate_report(analyzed)
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write(report)
        
        print(f"\n✅ 分析完成！")
        print(f"📄 报告: {report_path}")
        print(f"📊 数据: {json_path}")
        
        # 打印Top 5摘要
        print("\n🏆 Top 5 最值得关注竞对:")
        sorted_accounts = sorted(analyzed, key=lambda x: x.get('overall_score', 0), reverse=True)
        for i, acc in enumerate(sorted_accounts[:5], 1):
            print(f"  {i}. [{acc['overall_score']:.1f}分] {acc['platform']}@{acc['account_name']} ({acc['fans_count']:,}粉)")
            print(f"      核心发现: {acc['key_findings'][:80]}...")
        
        return

    elif command == "extract-topics":
        # 从已分析的数据提取选题
        top_n = int(sys.argv[3]) if len(sys.argv) > 3 else 20
        
        with open(input_path, 'r', encoding='utf-8') as f:
            analyzed_data = json.load(f)
        
        topics = extractor.extract_hot_topics(analyzed_data, top_n=top_n)
        
        # 保存选题，格式兼容现有选题模块
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_dir = Path(__file__).parent.parent.parent.parent / "output" / "topics"
        output_dir.mkdir(parents=True, exist_ok=True)
        
        output_path = output_dir / f"{timestamp}_competitor_topics.json"
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(topics, f, ensure_ascii=False, indent=2)
        
        print(f"✅ 提取了 {len(topics)} 个热门选题")
        print(f"📁 保存到: {output_path}")
        print("\n🔥 示例选题:")
        for i, t in enumerate(topics[:5], 1):
            print(f"  {i}. {t['title']} (参考: {t['reference']})")
        
        return

    elif command == "discover":
        # 自动发现竞对
        niche = input_path
        if not niche:
            print("❌ 请提供赛道名称")
            return
        
        platforms_str = sys.argv[3] if len(sys.argv) > 3 else None
        platforms = platforms_str.split(',') if platforms_str else None
        
        print(f"🔍 开始自动发现「{niche}」赛道的竞对...")
        llm = get_llm_client()
        discoverer = AutoDiscover(llm)
        result = discoverer.discover_competitors(niche, platforms)
        
        # 保存结果
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_dir = Path(__file__).parent.parent.parent.parent / "output" / "discovery"
        output_dir.mkdir(parents=True, exist_ok=True)
        output_path = output_dir / f"{timestamp}_discovery_{niche.replace('+', '_')}.json"
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
        
        print(f"\n✅ 发现完成，请使用以下关键词进行搜索：")
        for i, kw in enumerate(result['keywords'], 1):
            print(f"  {i}. {kw}")
        print(f"\n📄 结果保存到: {output_path}")
        print("\n接下来可以通过 websearch 搜索这些关键词，然后将结果整理后进行分析。")
        return

    elif command == "crawl":
        # 爬虫调度子命令
        subcommand = input_path
        if not subcommand:
            print("❌ 请提供子命令: update-all, update-scheduled, add")
            return
        
        scheduler = CrawlerScheduler()
        
        if subcommand == "update-all":
            result = scheduler.update_all_accounts()
            print("\n📊 更新汇总:")
            print(f"  总计: {result['total']}")
            print(f"  成功: {result['success']}")
            print(f"  失败: {result['failed']}")
            return
        
        elif subcommand == "update-scheduled":
            result = scheduler.run_scheduled_update()
            if result.get('status') == 'noop':
                print(f"✅ {result['message']}")
            else:
                print(f"\n📊 更新汇总:")
                print(f"  总计: {result['total']}")
                print(f"  成功: {result['success']}")
                print(f"  失败: {result['failed']}")
            return
        
        elif subcommand == "add":
            # 解析参数
            import argparse
            parser = argparse.ArgumentParser()
            parser.add_argument('--platform', required=True)
            parser.add_argument('--name', required=True)
            parser.add_argument('--url', required=True)
            parser.add_argument('--fans', type=int, default=0)
            args = parser.parse_args(sys.argv[3:])
            
            account_id = scheduler.add_account_for_monitoring(
                platform=args.platform,
                account_name=args.name,
                account_url=args.url,
                current_fans_count=args.fans
            )
            print(f"✅ 已添加账号到监控，ID: {account_id}")
            print("⏰ 系统将每2小时自动更新一次该账号的运营数据")
            return
        
        else:
            print(f"❌ 未知子命令: {subcommand}")
            return

    else:
        print(f"❌ 未知命令: {command}")

if __name__ == "__main__":
    main()
