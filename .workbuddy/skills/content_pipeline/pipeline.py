#!/usr/bin/env python3
"""
AI Agent 内容生产流水线 - 执行脚本
支持命令行调用：python pipeline.py [command] [args]
"""
import json
import sys
import os
from datetime import datetime
from pathlib import Path

# 导入LLM客户端
sys.path.append(str(Path(__file__).parent.parent.parent.parent / "scripts" / "utils"))
from llm_client import get_llm_client

class ContentPipeline:
    def __init__(self, base_dir=None):
        if base_dir is None:
            base_dir = Path(__file__).parent.parent.parent.parent
        
        self.base_dir = Path(base_dir)
        self.output_dir = self.base_dir / "output"
        
        # 规范输出子目录
        self.topics_dir = self.output_dir / "topics"
        self.outlines_dir = self.output_dir / "outlines"
        self.contents_dir = self.output_dir / "contents"
        self.reports_dir = self.output_dir / "reports"
        
        # 创建所有目录
        for d in [self.topics_dir, self.outlines_dir, self.contents_dir, self.reports_dir]:
            d.mkdir(parents=True, exist_ok=True)
        
        # 初始化LLM客户端
        self.llm = get_llm_client()
    
    def _generate_slug(self, text: str, max_len: int = 30) -> str:
        """生成文件名友好的slug"""
        import re
        text = re.sub(r'[^\w\s-]', '', text.lower())
        text = re.sub(r'[-\s]+', '-', text).strip('-')
        return text[:max_len]
    
    def generate_topics(self, count=10, niche="AI+人性成长"):
        """
        Agent 1: 选题生成
        """
        print(f"📊 正在生成 {count} 个「{niche}」选题...")
        
        try:
            topics = self.llm.generate_topics(count, niche)
        except Exception as e:
            print(f"❌ 选题生成失败: {str(e)}")
            # 降级到模拟数据
            print("⚠️  使用模拟数据继续...")
            topics = [
                {
                    "title": "AI Agent 如何把内容生产效率提升 10 倍",
                    "score": 92,
                    "keywords": ["AI Agent", "内容生产", "自动化", "效率工具"],
                    "platforms": ["微信公众号", "知乎", "LinkedIn"],
                    "highlight": "AI Agent 话题持续升温，效率提升维度覆盖不足"
                }
            ]
        
        # 保存选题到规范目录
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        slug = self._generate_slug(niche)
        filename = self.topics_dir / f"{timestamp}_topics_{slug}.json"
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(topics, f, ensure_ascii=False, indent=2)
        
        print(f"✅ 选题已生成，共 {len(topics)} 个")
        print(f"📁 保存到: {filename}")
        
        # 打印 Top 选题
        print("\n🔥 TOP 可模仿爆款选题:")
        for i, t in enumerate(topics[:5], 1):
            score = t.get('score', t.get('heat_score', 80))
            ref = t.get('reference', '原创选题')
            imitate_tips = t.get('imitate_tips', '')
            print(f"  {i}. [{score}分] {t['title']}")
            print(f"      📌 参考来源: {ref}")
            if imitate_tips:
                print(f"      💡 模仿建议: {imitate_tips[:60]}..." if len(imitate_tips) > 60 else f"      💡 模仿建议: {imitate_tips}")
            print()
        
        return topics
    
    def generate_outline(self, topic_title, platform="全平台", audience="关注个人成长与AI提效的用户"):
        """
        Agent 2: 大纲生成
        """
        print(f"\n📐 正在为选题生成大纲: {topic_title}")
        
        try:
            outline = self.llm.generate_outline(topic_title)
        except Exception as e:
            print(f"❌ 大纲生成失败: {str(e)}")
            # 降级到基础大纲
            outline = f"# 大纲：{topic_title}\n\n## 引言\n## 主体内容\n## 总结"
        
        # 保存大纲到规范目录
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        slug = self._generate_slug(topic_title)
        filename = self.outlines_dir / f"{timestamp}_outline_{slug}.md"
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(f"# 大纲：{topic_title}\n\n")
            f.write(f"- 目标平台：{platform}\n")
            f.write(f"- 目标受众：{audience}\n")
            f.write(f"- 生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            f.write("---\n\n")
            f.write(outline)
        
        print(f"✅ 大纲已生成")
        print(f"📁 保存到: {filename}")
        
        return outline, str(filename)
    
    def generate_content(self, outline, topic_title, content_type="long_article"):
        """
        Agent 3: 内容写作
        """
        print(f"\n✍️ 正在生成内容 ({content_type})...")
        
        try:
            content = self.llm.generate_content(outline, topic_title)
        except Exception as e:
            print(f"❌ 内容生成失败: {str(e)}")
            content = f"# {topic_title}\n\n内容生成失败，请检查API配置。"
        
        # 保存内容到规范目录
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        slug = self._generate_slug(topic_title)
        filename = self.contents_dir / f"{timestamp}_article_{content_type}_{slug}.md"
        
        # 添加元信息头
        full_content = f"""---
topic: {topic_title}
format: {content_type}
status: draft
created_at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
generator: doubao-seed-2.0-lite
---

{content}
"""
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(full_content)
        
        word_count = len(content)
        print(f"✅ 内容已生成，约 {word_count} 字")
        print(f"📁 保存到: {filename}")
        
        return content, str(filename)
    
    def run_full_pipeline(self, topic_title=None, niche="AI+人性成长"):
        """一键跑通完整流程"""
        print("🚀 启动 AI Agent 内容生产流水线（豆包大模型驱动）")
        print("=" * 60)
        
        start_time = datetime.now()
        
        # Step 1: 选题
        topics = self.generate_topics(count=5, niche=niche)
        
        # Step 2: 大纲（用第一个选题，或指定选题）
        selected_topic = topic_title or topics[0]['title']
        outline, outline_path = self.generate_outline(selected_topic)
        
        # Step 3: 写作
        content, content_path = self.generate_content(outline, selected_topic)
        
        # 生成运行报告
        duration = (datetime.now() - start_time).total_seconds()
        report = f"""# 内容流水线运行报告
- 运行时间：{start_time.strftime('%Y-%m-%d %H:%M:%S')}
- 耗时：{duration:.1f} 秒
- 生成选题数：{len(topics)} 个
- 选定选题：{selected_topic}
- 大纲文件：{outline_path}
- 内容文件：{content_path}
- 内容字数：{len(content)} 字
- 模型：doubao-seed-2.0-lite
"""
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        report_path = self.reports_dir / f"{timestamp}_pipeline_run_report.md"
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write(report)
        
        print("\n" + "=" * 60)
        print(f"🎉 全流程完成！耗时 {duration:.1f} 秒")
        print(f"📄 运行报告：{report_path}")
        print("📊 下一阶段：SEO 优化 + 审核 + 多平台分发")
        
        return {
            "topics": topics,
            "selected_topic": selected_topic,
            "outline": outline,
            "content": content,
            "report_path": str(report_path)
        }


def main():
    # 项目根目录
    base_dir = Path(__file__).parent.parent.parent.parent
    pipeline = ContentPipeline(base_dir)
    
    if len(sys.argv) < 2:
        print("""
🤖 AI Agent 内容生产流水线（豆包大模型驱动）

用法:
  python pipeline.py topic [count] [niche]   # 生成选题
  python pipeline.py outline <title>         # 生成大纲
  python pipeline.py write                   # 生成内容（需要先生成大纲）
  python pipeline.py run [topic_title]       # 一键跑通全流程

示例:
  python pipeline.py topic 10 "AI+个人成长"
  python pipeline.py outline "AI如何提升学习效率"
  python pipeline.py run "AI Agent 10倍效率提升"
        """)
        return
    
    command = sys.argv[1]
    
    if command == "topic":
        count = int(sys.argv[2]) if len(sys.argv) > 2 else 10
        niche = sys.argv[3] if len(sys.argv) > 3 else "AI+人性成长"
        pipeline.generate_topics(count, niche)
    
    elif command == "outline":
        if len(sys.argv) < 3:
            print("❌ 请指定选题标题")
            return
        title = sys.argv[2]
        pipeline.generate_outline(title)
    
    elif command == "write":
        # 默认用最新的大纲
        outline_files = sorted(pipeline.outlines_dir.glob("*.md"), reverse=True)
        if not outline_files:
            print("❌ 请先生成大纲：python pipeline.py outline <标题>")
            return
        latest_outline = outline_files[0]
        with open(latest_outline, 'r', encoding='utf-8') as f:
            outline_content = f.read()
        # 从文件名提取标题
        title = latest_outline.stem.split("_outline_")[-1].replace("-", " ")
        pipeline.generate_content(outline_content, title)
    
    elif command == "run":
        topic_title = sys.argv[2] if len(sys.argv) > 2 else None
        pipeline.run_full_pipeline(topic_title)
    
    else:
        print(f"❌ 未知命令: {command}")


if __name__ == "__main__":
    main()
