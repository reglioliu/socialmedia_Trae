"""
选题提取器 - 从竞对爆款提取热门选题，做差异化生成
"""

import json
from typing import List, Dict

class TopicExtractor:
    def __init__(self, llm_client):
        self.llm = llm_client
    
    def extract_hot_topics(self, analyzed_accounts: List[Dict], top_n: int = 20, niche: str = "AI+人性成长") -> List[Dict]:
        """
        从已分析的竞对账号中提取热门选题，生成差异化选题
        """
        # 收集所有爆款内容
        all_hot_posts = []
        for acc in analyzed_accounts:
            # 按账号评分加权，高分账号贡献更多
            weight = int(acc['overall_score'] // 1) + 1
            posts = acc.get('hot_posts', [])[:5]  # 每个账号最多取5个爆款
            for post in posts:
                all_hot_posts.append({
                    'title': post if isinstance(post, str) else post.get('title', str(post)),
                    'platform': acc['platform'],
                    'account_name': acc['account_name'],
                    'fans_count': acc['fans_count'],
                    'weight': weight
                })
        
        prompt = self._build_extraction_prompt(all_hot_posts, top_n, niche)
        
        try:
            result = self.llm.completion(prompt)
            topics = self._parse_topics_result(result)
        except Exception as e:
            # 降级处理，直接提取标题
            topics = []
            for post in all_hot_posts[:top_n]:
                topics.append({
                    'title': post['title'],
                    'score': 80,
                    'keywords': [],
                    'platforms': [post['platform']],
                    'highlight': f"来自竞对爆款 {post['platform']}@{post['account_name']}",
                    'reference': f"{post['platform']} @ {post['account_name']} ({post['fans_count']:,}粉)",
                    'imitate_tips': "研究原爆款结构，做差异化内容改编"
                })
        
        return topics
    
    def _build_extraction_prompt(self, hot_posts: List[Dict], top_n: int, niche: str) -> str:
        posts_text = ""
        for i, post in enumerate(hot_posts, 1):
            posts_text += f"{i}. {post['title']} → 来源: {post['platform']} @ {post['account_name']}\n"
        
        prompt = f"""我们的赛道是「{niche}」，以上是从竞对账号收集到的爆款内容标题。

请你基于这些爆款，生成 {top_n} 个差异化选题，适合我们账号创作。要求：
1. 选题要蹭原爆款的热度，但内容角度要差异化，不要完全相同
2. 每个选题给出热度评分(0-100，越高越热)
3. 标注参考来源（哪个竞对账号给的灵感）
4. 给出具体的模仿建议，告诉我们可以从原爆款学到什么结构/角度，然后如何差异化

请严格按以下JSON格式输出，只输出JSON数组:
[
  {{
    "title": "选题标题",
    "score": 热度评分0-100,
    "keywords": ["关键词1", "关键词2"],
    "platforms": ["抖音", "B站"],
    "highlight": "这个选题的核心亮点是什么，为什么会爆",
    "reference": "参考来源: 平台 @ 账号名 (粉丝数) + 原爆款优势",
    "imitate_tips": "具体模仿改编建议，我们该怎么做这个选题"
  }}
]
"""
        return prompt + "\n" + posts_text
    
    def _parse_topics_result(self, llm_output: str) -> List[Dict]:
        """解析LLM输出的选题JSON"""
        import re
        try:
            # 查找JSON数组
            json_match = re.search(r'```json\n?(.*?)\n?```', llm_output, re.DOTALL)
            if json_match:
                llm_output = json_match.group(1)
            elif re.search(r'\[.*\]', llm_output, re.DOTALL):
                json_match = re.search(r'(\[.*\])', llm_output, re.DOTALL)
                llm_output = json_match.group(1)
            
            return json.loads(llm_output)
        except Exception as e:
            # 解析失败，尝试逐行提取
            topics = []
            lines = llm_output.split('\n')
            count = 1
            for line in lines:
                line = line.strip()
                if line and (line.startswith('**') or line.startswith('*') or line.startswith(str(count) + '.')):
                    title = line.lstrip('* 0123456789.-')
                    topics.append({
                        'title': title,
                        'score': 75,
                        'keywords': [],
                        'platforms': [],
                        'highlight': '从竞对爆款提取的选题',
                        'reference': '多个竞对爆款参考',
                        'imitate_tips': '差异化改编'
                    })
                    count += 1
            return topics
