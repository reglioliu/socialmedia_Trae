#!/usr/bin/env python3
"""
自动发现模块 - 基于赛道自动发现竞对账号和热门内容
功能：
1. 根据赛道生成多维度搜索关键词
2. 通过WebSearch搜索30日内的高互动内容
3. 从搜索结果中识别竞对账号
4. 提取内容互动数据（点赞/转发/评论/收藏）
"""

import json
import re
from datetime import datetime, timedelta
from typing import List, Dict, Optional
from urllib.parse import quote

class AutoDiscover:
    def __init__(self, llm_client):
        self.llm = llm_client
        
    def generate_search_keywords(self, niche: str, platforms: List[str] = None) -> List[str]:
        """根据赛道生成多维度搜索关键词"""
        platforms = platforms or ["抖音", "B站", "视频号"]
        platform_str = "、".join(platforms)
        
        prompt = f"""
你现在需要为自媒体赛道「{niche}」生成搜索关键词，用于在{platform_str}搜索热门内容和竞对账号。

要求：
1. 生成10-15个关键词
2. 包含不同维度：
   - 赛道核心关键词
   - "AI+人性成长" 这类组合关键词
   - "干货" "教程" "分享" 这类内容形容词
   - "TOP" "推荐" "合集" 这类热门内容词
   - "博主" "账号" "UP主" 这类账号搜索词
3. 关键词要适合搜索引擎搜索，能找到近期热门内容
4. 每个关键词不超过10个字

输出格式：直接返回JSON数组，不要其他内容。
"""
        response = self.llm.chat(prompt)
        # 解析响应，提取JSON
        try:
            # 尝试直接解析
            keywords = json.loads(response.strip())
        except:
            # 如果失败，尝试从文本中提取
            keywords = self._extract_json_from_text(response)
        
        return keywords[:15]
    
    def _extract_json_from_text(self, text: str) -> List[str]:
        """从文本中提取JSON数组"""
        import re
        pattern = r'\[.*?\]'
        matches = re.findall(pattern, text, re.DOTALL)
        if matches:
            try:
                return json.loads(matches[0])
            except:
                pass
        # 如果还是失败，按行分割
        lines = text.strip().split('\n')
        keywords = []
        for line in lines:
            line = line.strip()
            if line and (line.startswith('-') or line.startswith('*') or line[0].isdigit()):
                keyword = re.sub(r'^[-*]\s*|^\d+\.\s*', '', line).strip()
                if keyword:
                    keywords.append(keyword)
        return keywords
    
    def filter_recent_content(self, search_results: List[Dict], days: int = 30) -> List[Dict]:
        """过滤出最近N天的内容"""
        cutoff = datetime.now() - timedelta(days=days)
        recent_results = []
        
        for result in search_results:
            pub_time = result.get('published_at')
            if not pub_time:
                # 如果没有时间，假设是近期的
                recent_results.append(result)
                continue
                
            if isinstance(pub_time, str):
                # 尝试解析时间
                try:
                    pub_dt = datetime.fromisoformat(pub_time.replace('Z', '+00:00'))
                    if pub_dt >= cutoff:
                        recent_results.append(result)
                except:
                    # 解析失败也保留
                    recent_results.append(result)
            else:
                recent_results.append(result)
                
        return recent_results
    
    def filter_high_interaction(self, content_list: List[Dict], min_interaction: int = 100) -> List[Dict]:
        """过滤出高互动内容"""
        filtered = []
        for content in content_list:
            total_interaction = (
                content.get('likes', 0) + 
                content.get('comments', 0) * 3 + 
                content.get('forwards', 0) * 2 + 
                content.get('collects', 0) * 2
            )
            if total_interaction >= min_interaction:
                content['total_interaction'] = total_interaction
                filtered.append(content)
        
        # 按互动量排序
        filtered.sort(key=lambda x: x['total_interaction'], reverse=True)
        return filtered
    
    def extract_competitor_accounts(self, content_list: List[Dict], niche: str) -> List[Dict]:
        """从内容列表中识别竞对账号"""
        accounts = {}
        
        # 先按账号分组
        for content in content_list:
            account_name = content.get('account_name')
            if not account_name:
                continue
                
            platform = content.get('platform', '未知')
            
            if account_name not in accounts:
                accounts[account_name] = {
                    'platform': platform,
                    'account_name': account_name,
                    'avatar_url': content.get('avatar_url'),
                    'fans_count': content.get('fans_count', 0),
                    'contents': [],
                    'total_interaction': 0,
                    'hot_content_count': 0
                }
            
            accounts[account_name]['contents'].append({
                'title': content.get('title'),
                'url': content.get('url'),
                'likes': content.get('likes', 0),
                'comments': content.get('comments', 0),
                'published_at': content.get('published_at'),
                'total_interaction': content.get('total_interaction', 0)
            })
            accounts[account_name]['total_interaction'] += content.get('total_interaction', 0)
            if content.get('total_interaction', 0) >= 1000:
                accounts[account_name]['hot_content_count'] += 1
        
        # 转换为列表并排序
        account_list = list(accounts.values())
        account_list.sort(key=lambda x: x['total_interaction'], reverse=True)
        
        # 计算平均互动
        for acc in account_list:
            acc['avg_interaction'] = acc['total_interaction'] / len(acc['contents'])
            # 估算更新频率
            if len(acc['contents']) >= 3:
                acc['update_frequency_per_week'] = round(len(acc['contents']) / 4, 1)
            else:
                acc['update_frequency_per_week'] = 1
        
        return account_list
    
    def discover_competitors(
        self, 
        niche: str, 
        platforms: List[str] = None, 
        days: int = 30, 
        min_interaction: int = 100
    ) -> Dict:
        """
        全自动发现竞对：
        1. 生成关键词
        2. 搜索内容
        3. 过滤近期高互动
        4. 提取竞对账号
        """
        print(f"🔍 为赛道「{niche}」自动发现竞对账号...")
        
        # 1. 生成关键词
        keywords = self.generate_search_keywords(niche, platforms)
        print(f"✓ 生成 {len(keywords)} 个搜索关键词: {', '.join(keywords[:5])}{'...' if len(keywords) > 5 else ''}")
        
        # 2. 这里调用WebSearch，实际由上层处理
        # 这里返回结构化结果，上层执行搜索
        return {
            'niche': niche,
            'platforms': platforms or [],
            'keywords': keywords,
            'discovered_at': datetime.now().isoformat(),
            'status': 'ready_for_search'
        }

if __name__ == "__main__":
    # 测试
    from scripts.utils.llm_client import get_llm_client
    llm = get_llm_client()
    discover = AutoDiscover(llm)
    keywords = discover.generate_search_keywords("AI+人性成长")
    print(json.dumps(keywords, indent=2, ensure_ascii=False))
