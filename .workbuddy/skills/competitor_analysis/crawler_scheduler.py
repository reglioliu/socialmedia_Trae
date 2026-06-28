#!/usr/bin/env python3
"""
爬虫调度模块
- 定时调度：每2小时更新一次监控账号的运营数据
- 集成bibigpt采集脚本
- 支持增量更新
"""

import json
import subprocess
import sys
from datetime import datetime, timedelta
from typing import List, Dict, Optional
from pathlib import Path

from pg_storage import CompetitorPGStorage

class CrawlerScheduler:
    """爬虫调度器"""
    
    def __init__(self, storage: CompetitorPGStorage = None):
        self.storage = storage or CompetitorPGStorage()
        self.bibigpt_script_path = self._find_bibigpt_script()
    
    def _find_bibigpt_script(self) -> Path:
        """查找bibigpt采集脚本路径"""
        # 常见位置
        possible_paths = [
            Path.home() / "scripts" / "bibigpt" / "crawl.py",
            Path(__file__).parent.parent.parent.parent / "scripts" / "bibigpt" / "crawl.py",
            Path("/usr/local/bin/bibigpt"),
        ]
        
        for path in possible_paths:
            if path.exists():
                return path
        
        # 返回默认位置，后续可配置
        default_path = Path(__file__).parent.parent.parent.parent / "scripts" / "bibigpt" / "crawl.py"
        print(f"⚠️  未找到bibigpt脚本，默认路径: {default_path}")
        return default_path
    
    def crawl_account(self, platform: str, account_url: str) -> Dict:
        """使用bibigpt采集单个账号数据"""
        print(f"🕷️  开始采集 {platform} 账号: {account_url}")
        
        if not self.bibigpt_script_path.exists():
            raise FileNotFoundError(f"bibigpt脚本不存在: {self.bibigpt_script_path}\n请配置正确路径")
        
        # 调用bibigpt脚本
        cmd = [
            sys.executable,
            str(self.bibigpt_script_path),
            "--platform", platform,
            "--url", account_url,
            "--output", "json"
        ]
        
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
            if result.returncode != 0:
                print(f"❌ 采集失败: {result.stderr}")
                raise Exception(f"采集失败: {result.stderr}")
            
            # 解析输出
            data = json.loads(result.stdout)
            print(f"✓ 采集完成，粉丝: {data.get('fans_count', 0)}, 作品数: {data.get('total_posts', 0)}")
            return data
            
        except subprocess.TimeoutExpired:
            raise Exception("采集超时（5分钟）")
    
    def update_all_accounts(self):
        """更新所有活跃账号的数据"""
        print("🔄 开始更新所有活跃账号...")
        
        accounts = self.storage.get_all_active_accounts()
        print(f"📋 发现 {len(accounts)} 个活跃监控账号")
        
        results = []
        for acc in accounts:
            try:
                # 采集数据
                if not acc.get('account_url'):
                    print(f"⚠️  跳过 {acc['account_name']} - 没有URL")
                    continue
                    
                data = self.crawl_account(acc['platform'], acc['account_url'])
                
                # 保存到数据库
                self.storage.save_metrics(
                    account_id=acc['id'],
                    fans_count=data.get('fans_count', acc['current_fans_count']),
                    total_posts=data.get('total_posts', 0),
                    avg_likes=data.get('avg_likes'),
                    avg_comments=data.get('avg_comments'),
                    avg_forwards=data.get('avg_forwards'),
                    metadata=data
                )
                
                # 保存最新作品
                recent_posts = data.get('recent_posts', [])
                for post in recent_posts:
                    self.storage.save_content(
                        account_id=acc['id'],
                        content_id=post.get('content_id'),
                        content_url=post.get('url'),
                        title=post.get('title'),
                        published_at=post.get('published_at'),
                        likes=post.get('likes', 0),
                        comments=post.get('comments', 0),
                        forwards=post.get('forwards', 0),
                        collects=post.get('collects', 0)
                    )
                
                results.append({
                    'account_id': acc['id'],
                    'account_name': acc['account_name'],
                    'status': 'success',
                    'fans_count': data.get('fans_count'),
                    'posts_updated': len(recent_posts)
                })
                
            except Exception as e:
                print(f"❌ 更新失败 {acc['account_name']}: {str(e)}")
                results.append({
                    'account_id': acc['id'],
                    'account_name': acc['account_name'],
                    'status': 'error',
                    'error': str(e)
                })
        
        # 输出汇总
        success = sum(1 for r in results if r['status'] == 'success')
        print(f"\n✅ 更新完成: {success}/{len(results)} 成功")
        
        return {
            'timestamp': datetime.now().isoformat(),
            'total': len(results),
            'success': success,
            'failed': len(results) - success,
            'details': results
        }
    
    def needs_update(self, account: Dict, hours: int = 2) -> bool:
        """检查账号是否需要更新"""
        if not account.get('last_crawled_at'):
            return True
        
        now = datetime.now()
        last = account['last_crawled_at']
        if isinstance(last, str):
            from dateutil import parser
            last = parser.parse(last)
        
        delta = now - last
        return delta > timedelta(hours=hours)
    
    def run_scheduled_update(self):
        """运行计划更新，只更新需要更新的账号"""
        accounts = self.storage.get_all_active_accounts()
        to_update = [acc for acc in accounts if self.needs_update(acc)]
        
        print(f"📅 计划更新: {len(to_update)}/{len(accounts)} 个账号需要更新")
        
        if not to_update:
            print("✅ 所有账号都是最新的，无需更新")
            return {'status': 'noop', 'message': 'All accounts up to date'}
        
        return self.update_all_accounts()
    
    def add_account_for_monitoring(self, platform: str, account_name: str, account_url: str, **kwargs) -> int:
        """添加账号到监控列表"""
        account_id = self.storage.add_account(
            platform=platform,
            account_name=account_name,
            account_url=account_url,
            **kwargs
        )
        
        print(f"✅ 已添加账号 {platform}@{account_name} 到监控，ID: {account_id}")
        
        # 立即采集一次
        try:
            data = self.crawl_account(platform, account_url)
            self.storage.save_metrics(
                account_id=account_id,
                fans_count=data.get('fans_count', 0),
                total_posts=data.get('total_posts', 0),
                avg_likes=data.get('avg_likes'),
                avg_comments=data.get('avg_comments'),
                metadata=data
            )
        except Exception as e:
            print(f"⚠️  初始采集失败: {str(e)}，将在下次计划更新重试")
        
        return account_id

def main():
    """命令行入口"""
    import argparse
    parser = argparse.ArgumentParser(description='竞对数据爬虫调度')
    parser.add_argument('action', choices=['update-all', 'update-scheduled', 'add-account'])
    parser.add_argument('--platform', help='平台')
    parser.add_argument('--name', help='账号名称')
    parser.add_argument('--url', help='账号URL')
    parser.add_argument('--fans', type=int, default=0, help='初始粉丝数')
    
    args = parser.parse_args()
    
    scheduler = CrawlerScheduler()
    
    if args.action == 'update-all':
        result = scheduler.update_all_accounts()
        print(json.dumps(result, indent=2, ensure_ascii=False))
    
    elif args.action == 'update-scheduled':
        result = scheduler.run_scheduled_update()
        print(json.dumps(result, indent=2, ensure_ascii=False))
    
    elif args.action == 'add-account':
        if not all([args.platform, args.name, args.url]):
            print("❌ 添加账号需要 --platform, --name, --url")
            sys.exit(1)
        account_id = scheduler.add_account_for_monitoring(
            platform=args.platform,
            account_name=args.name,
            account_url=args.url,
            current_fans_count=args.fans
        )
        print(f"✅ 已添加，账号ID: {account_id}")

if __name__ == "__main__":
    main()
