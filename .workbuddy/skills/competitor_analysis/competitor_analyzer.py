"""
竞对账号分析器 - 多维度评估竞对账号
"""

import json
from typing import List, Dict

class CompetitorAnalyzer:
    def __init__(self, llm_client):
        self.llm = llm_client
    
    def score_fans_count(self, fans_count: int) -> float:
        """粉丝数量打分 - 偏好1-10万粉区间"""
        if 10000 <= fans_count <= 100000:
            return 5.0
        elif 100000 < fans_count <= 300000:
            return 4.0
        elif 300000 < fans_count <= 500000:
            return 3.0
        elif fans_count < 10000:
            return 3.0 if fans_count > 1000 else 1.0
        else: # > 50万
            return 1.0
    
    def score_update_frequency(self, posts_per_week: float) -> float:
        """更新频率打分 - 偏好高频更新"""
        if posts_per_week >= 3:
            return 5.0
        elif posts_per_week >= 1:
            return 3.0
        else:
            return 1.0
    
    def calculate_interaction_rate(self, avg_interaction: int, fans_count: int) -> float:
        """计算互动率"""
        if fans_count == 0:
            return 0
        return avg_interaction / fans_count
    
    def score_interaction(self, avg_interaction: int, fans_count: int) -> float:
        """互动率打分"""
        rate = self.calculate_interaction_rate(avg_interaction, fans_count)
        if rate >= 0.05: # 5%+
            return 5.0
        elif rate >= 0.02:
            return 4.0
        elif rate >= 0.01:
            return 3.0
        elif rate >= 0.005:
            return 2.0
        else:
            return 1.0
    
    def analyze_account(self, account_info: Dict) -> Dict:
        """
        分析单个竞对账号
        输入包含: platform, account_name, fans_count, avg_interaction, 
                  update_frequency_per_week, recent_posts
        """
        # 基础指标打分
        fans_score = self.score_fans_count(account_info.get('fans_count', 0))
        freq_score = self.score_update_frequency(account_info.get('update_frequency_per_week', 1))
        interact_score = self.score_interaction(
            account_info.get('avg_interaction', 0),
            account_info.get('fans_count', 0)
        )
        
        # LLM做内容质量和运营策略分析
        prompt = self._build_analysis_prompt(account_info)
        
        try:
            llm_result = self.llm.completion(prompt)
            # 解析LLM返回的结构化结果
            parsed = self._parse_llm_analysis(llm_result)
        except Exception as e:
            # 降级处理
            parsed = {
                'content_quality_score': 3.0,
                'imitateability_score': 3.0,
                'key_findings': '分析失败，使用默认分数',
                'content_categories': [],
                'operation_tactics': {},
                'hot_posts': []
            }
        
        # 计算总分（权重可调整）
        overall_score = (
            fans_score * 0.15 +
            freq_score * 0.2 +
            interact_score * 0.25 +
            parsed.get('content_quality_score', 3) * 0.2 +
            parsed.get('imitateability_score', 3) * 0.2
        )
        
        result = {
            **account_info,
            'scores': {
                'fans_score': fans_score,
                'frequency_score': freq_score,
                'interaction_score': interact_score,
                'content_quality_score': parsed.get('content_quality_score', 3),
                'imitateability_score': parsed.get('imitateability_score', 3)
            },
            'overall_score': overall_score,
            'interaction_rate': self.calculate_interaction_rate(
                account_info.get('avg_interaction', 0),
                account_info.get('fans_count', 0)
            ),
            'key_findings': parsed.get('key_findings', ''),
            'content_categories': parsed.get('content_categories', []),
            'operation_tactics': parsed.get('operation_tactics', {}),
            'hot_posts': parsed.get('hot_posts', [])
        }
        
        return result
    
    def batch_analyze(self, accounts: List[Dict]) -> List[Dict]:
        """批量分析多个账号"""
        results = []
        for acc in accounts:
            analyzed = self.analyze_account(acc)
            results.append(analyzed)
        return results
    
    def generate_report(self, analyzed_accounts: List[Dict]) -> str:
        """生成Markdown分析报告"""
        sorted_accounts = sorted(analyzed_accounts, key=lambda x: x['overall_score'], reverse=True)
        
        report_lines = [
            "# 竞对账号分析报告\n",
            f"**生成时间**: {__import__('datetime').datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n",
            f"**分析账号数**: {len(analyzed_accounts)}\n",
            "---\n\n",
            "## 🏆 Top 10 最值得关注竞对\n\n"
        ]
        
        # Top 10表格
        report_lines.append("| 排名 | 平台 | 账号名称 | 粉丝数 | 互动率 | 总分 | 核心发现 |\n")
        report_lines.append("|------|------|----------|--------|--------|------|----------|\n")
        
        for i, acc in enumerate(sorted_accounts[:10], 1):
            rate = f"{acc['interaction_rate']*100:.1f}%"
            report_lines.append(
                f"| {i} | {acc['platform']} | {acc['account_name']} | "
                f"{acc['fans_count']:,} | {rate} | {acc['overall_score']:.1f} | "
                f"{acc['key_findings'][:60]} |\n"
            )
        
        report_lines.append("\n---\n\n## 📊 各账号详细分析\n\n")
        
        for i, acc in enumerate(sorted_accounts, 1):
            report_lines.append(f"### {i}. {acc['platform']} @ {acc['account_name']}\n\n")
            report_lines.append(f"- **粉丝数**: {acc['fans_count']:,}\n")
            report_lines.append(f"- **平均互动**: {acc.get('avg_interaction', 'N/A')}\n")
            report_lines.append(f"- **互动率**: {acc['interaction_rate']*100:.2f}%\n")
            report_lines.append(f"- **周更频率**: {acc.get('update_frequency_per_week', 'N/A')}\n")
            report_lines.append(f"- **综合评分**: {acc['overall_score']:.2f}/5.0\n\n")
            
            report_lines.append(f"**核心发现**: {acc['key_findings']}\n\n")
            
            if acc['content_categories']:
                report_lines.append("**主要内容板块**: " + ", ".join(acc['content_categories']) + "\n\n")
            
            if acc['operation_tactics']:
                report_lines.append("**运营策略观察**:\n")
                for tactic, value in acc['operation_tactics'].items():
                    report_lines.append(f"- {tactic}: {value}\n")
                report_lines.append("\n")
            
            if acc['hot_posts']:
                report_lines.append("**爆款内容**:\n")
                for post in acc['hot_posts'][:5]:
                    report_lines.append(f"- {post}\n")
                report_lines.append("\n")
            
            report_lines.append("---\n\n")
        
        # 总结建议
        report_lines.append("\n## 💡 分析总结与选题建议\n\n")
        
        # 统计高频内容分类
        all_categories = []
        for acc in sorted_accounts:
            all_categories.extend(acc['content_categories'])
        
        from collections import Counter
        category_counts = Counter(all_categories)
        
        if category_counts:
            report_lines.append("**热门内容方向排行**（竞对多次提及）:\n\n")
            for cat, cnt in category_counts.most_common(10):
                report_lines.append(f"- {cat}: {cnt}次提及\n")
            report_lines.append("\n")
        
        report_lines.append("## 📋 后续行动建议\n\n")
        report_lines.append("1. 优先研究Top 5竞对的内容结构和运营策略\n")
        report_lines.append("2. 从爆款内容中提取选题，做差异化改编\n")
        report_lines.append("3. 每周增量补充5-10个新竞对，持续更新分析\n")
        report_lines.append("4. 验证方向正确后，再考虑开发爬虫全自动化\n")
        
        return "".join(report_lines)
    
    def _build_analysis_prompt(self, account_info: Dict) -> str:
        """构建LLM分析提示词"""
        recent_posts = account_info.get('recent_posts', [])
        posts_text = ""
        for i, post in enumerate(recent_posts[:10], 1):
            title = post.get('title', str(post))
            likes = post.get('likes', 'N/A')
            posts_text += f"{i}. {title} (点赞: {likes})\n"
        
        prompt = f"""你是专业的自媒体内容分析师，请分析以下竞对账号数据，给出结构化评估。

账号信息:
- 平台: {account_info.get('platform')}
- 账号名称: {account_info.get('account_name')}
- 粉丝数: {account_info.get('fans_count'):,}
- 平均互动: {account_info.get('avg_interaction')}
- 每周更新频率: {account_info.get('update_frequency_per_week')}

最近内容:
{posts_text}

请按以下JSON格式输出分析结果（只输出JSON，不要其他内容）:
{{
  "content_quality_score": [0-5分，内容整体质量打分],
  "imitateability_score": [0-5分，内容制作门槛打分，越低门槛越高分],
  "key_findings": [一句话总结这个账号的核心优势和值得我们学习的点],
  "content_categories": [列出该账号主要的选题方向分类，3-5个词],
  "operation_tactics": {{
    "interaction_guide": [描述该账号如何引导互动评论关注，如果没观察到就写"无明显规律"],
    "title_pattern": [描述标题有什么套路规律],
    "monetization": [推测的变现路径，如果能看出来]
  }},
  "hot_posts": [列出你认为是爆款/高互动的文章标题，3-5个]
}}
"""
        return prompt
    
    def _parse_llm_analysis(self, llm_output: str) -> Dict:
        """解析LLM输出，尝试提取JSON"""
        # 尝试直接解析
        try:
            # 查找JSON块
            import re
            json_match = re.search(r'```json\n?(.*?)\n?```', llm_output, re.DOTALL)
            if json_match:
                llm_output = json_match.group(1)
            elif re.search(r'{.*}', llm_output, re.DOTALL):
                json_match = re.search(r'({.*})', llm_output, re.DOTALL)
                llm_output = json_match.group(1)
            
            return json.loads(llm_output)
        except Exception as e:
            # 解析失败，返回默认值
            return {
                'content_quality_score': 3.0,
                'imitateability_score': 3.0,
                'key_findings': f'LLM解析失败: {str(e)}',
                'content_categories': [],
                'operation_tactics': {},
                'hot_posts': []
            }
