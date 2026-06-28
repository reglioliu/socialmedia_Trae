#!/usr/bin/env python3
"""
PostgreSQL数据存储模块
存储竞对账号的运营数据，支持定时更新
"""

import json
import psycopg2
from psycopg2.extras import Json, RealDictCursor
from datetime import datetime
from typing import List, Dict, Optional
from pathlib import Path

class CompetitorPGStorage:
    """竞对数据PostgreSQL存储"""
    
    def __init__(self, conn_string: str = None):
        """
        初始化存储
        conn_string: PostgreSQL连接字符串，例如 "postgresql://user:password@localhost:5432/dbname"
        """
        self.conn_string = conn_string or self._load_conn_config()
        self.conn = None
        self._init_database()
    
    def _load_conn_config(self) -> str:
        """从配置文件加载连接信息"""
        config_path = Path(__file__).parent.parent.parent.parent / "configs" / "postgres.json"
        if config_path.exists():
            with open(config_path, 'r', encoding='utf-8') as f:
                config = json.load(f)
                return config.get('conn_string', "postgresql://localhost:5432/competitor_analysis")
        # 返回默认连接字符串
        return "postgresql://localhost:5432/competitor_analysis"
    
    def _get_connection(self):
        """获取数据库连接"""
        if self.conn is None or self.conn.closed:
            self.conn = psycopg2.connect(self.conn_string)
        return self.conn
    
    def _init_database(self):
        """初始化数据表结构"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        # 创建竞对账号表
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS competitor_accounts (
            id SERIAL PRIMARY KEY,
            platform VARCHAR(20) NOT NULL,
            account_name VARCHAR(100) NOT NULL,
            account_url VARCHAR(500),
            avatar_url VARCHAR(500),
            current_fans_count INTEGER DEFAULT 0,
            is_active BOOLEAN DEFAULT TRUE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            last_crawled_at TIMESTAMP,
            UNIQUE(platform, account_name)
        );
        """)
        
        # 创建运营数据表（每次采集一条历史记录）
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS competitor_metrics (
            id SERIAL PRIMARY KEY,
            account_id INTEGER NOT NULL,
            fans_count INTEGER NOT NULL,
            total_posts INTEGER DEFAULT 0,
            avg_likes NUMERIC,
            avg_comments NUMERIC,
            avg_forwards NUMERIC,
            last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            metadata JSONB,
            FOREIGN KEY (account_id) REFERENCES competitor_accounts(id)
        );
        """)
        
        # 创建内容表
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS competitor_contents (
            id SERIAL PRIMARY KEY,
            account_id INTEGER NOT NULL,
            content_id VARCHAR(100),
            content_url VARCHAR(1000),
            title TEXT,
            published_at TIMESTAMP,
            likes INTEGER DEFAULT 0,
            comments INTEGER DEFAULT 0,
            forwards INTEGER DEFAULT 0,
            collects INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (account_id) REFERENCES competitor_accounts(id),
            UNIQUE(account_id, content_id)
        );
        """)
        
        # 创建索引
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_metrics_account_id ON competitor_metrics(account_id);")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_contents_account_id ON competitor_contents(account_id);")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_accounts_platform ON competitor_accounts(platform);")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_accounts_active ON competitor_accounts(is_active);")
        
        conn.commit()
        cursor.close()
        print("✓ 数据库初始化完成")
    
    def add_account(self, platform: str, account_name: str, **kwargs) -> int:
        """添加竞对账号到监控列表"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute("""
            INSERT INTO competitor_accounts (platform, account_name, account_url, avatar_url, current_fans_count, is_active)
            VALUES (%s, %s, %s, %s, %s, %s)
            ON CONFLICT (platform, account_name) DO UPDATE
            SET account_url = EXCLUDED.account_url,
                avatar_url = EXCLUDED.avatar_url,
                current_fans_count = EXCLUDED.current_fans_count,
                updated_at = CURRENT_TIMESTAMP
            RETURNING id;
            """, (
                platform,
                account_name,
                kwargs.get('account_url'),
                kwargs.get('avatar_url'),
                kwargs.get('current_fans_count', 0),
                kwargs.get('is_active', True)
            ))
            account_id = cursor.fetchone()[0]
            conn.commit()
            return account_id
        finally:
            cursor.close()
    
    def save_metrics(self, account_id: int, fans_count: int, **kwargs) -> int:
        """保存一次运营数据快照"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        try:
            # 更新账号当前粉丝数
            cursor.execute("""
            UPDATE competitor_accounts
            SET current_fans_count = %s, last_crawled_at = CURRENT_TIMESTAMP, updated_at = CURRENT_TIMESTAMP
            WHERE id = %s;
            """, (fans_count, account_id))
            
            # 插入历史数据
            cursor.execute("""
            INSERT INTO competitor_metrics (account_id, fans_count, total_posts, avg_likes, avg_comments, avg_forwards, metadata)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            RETURNING id;
            """, (
                account_id,
                fans_count,
                kwargs.get('total_posts', 0),
                kwargs.get('avg_likes'),
                kwargs.get('avg_comments'),
                kwargs.get('avg_forwards'),
                Json(kwargs.get('metadata', {})) if kwargs.get('metadata') else None
            ))
            
            metric_id = cursor.fetchone()[0]
            conn.commit()
            return metric_id
        finally:
            cursor.close()
    
    def save_content(self, account_id: int, content_id: str, **kwargs) -> int:
        """保存单条内容数据"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute("""
            INSERT INTO competitor_contents (
                account_id, content_id, content_url, title, published_at,
                likes, comments, forwards, collects
            ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            ON CONFLICT (account_id, content_id) DO UPDATE
            SET likes = EXCLUDED.likes,
                comments = EXCLUDED.comments,
                forwards = EXCLUDED.forwards,
                collects = EXCLUDED.collects,
                last_updated = CURRENT_TIMESTAMP
            RETURNING id;
            """, (
                account_id,
                content_id,
                kwargs.get('content_url'),
                kwargs.get('title'),
                kwargs.get('published_at'),
                kwargs.get('likes', 0),
                kwargs.get('comments', 0),
                kwargs.get('forwards', 0),
                kwargs.get('collects', 0)
            ))
            
            content_id_db = cursor.fetchone()[0]
            conn.commit()
            return content_id_db
        finally:
            cursor.close()
    
    def get_all_active_accounts(self) -> List[Dict]:
        """获取所有活跃的监控账号"""
        conn = self._get_connection()
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        
        cursor.execute("""
        SELECT * FROM competitor_accounts WHERE is_active = TRUE ORDER BY created_at DESC;
        """)
        results = cursor.fetchall()
        cursor.close()
        return [dict(r) for r in results]
    
    def get_account_history(self, account_id: int) -> List[Dict]:
        """获取账号的历史指标数据"""
        conn = self._get_connection()
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        
        cursor.execute("""
        SELECT * FROM competitor_metrics
        WHERE account_id = %s ORDER BY last_updated DESC;
        """, (account_id,))
        results = cursor.fetchall()
        cursor.close()
        return [dict(r) for r in results]
    
    def get_account_growth(self, account_id: int) -> Dict:
        """计算账号粉丝增长"""
        history = self.get_account_history(account_id)
        if len(history) < 2:
            return {'growth': 0, 'growth_rate': 0}
        
        latest = history[0]
        oldest = history[-1]
        days = (latest['last_updated'] - oldest['last_updated']).days
        growth = latest['fans_count'] - oldest['fans_count']
        growth_rate = growth / (days if days > 0 else 1)
        
        return {
            'start_fans': oldest['fans_count'],
            'current_fans': latest['fans_count'],
            'growth': growth,
            'growth_per_day': growth_rate,
            'days_tracked': days
        }
    
    def deactivate_account(self, account_id: int):
        """停用账号监控"""
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute("""
        UPDATE competitor_accounts SET is_active = FALSE, updated_at = CURRENT_TIMESTAMP WHERE id = %s;
        """, (account_id,))
        conn.commit()
        cursor.close()
    
    def close(self):
        """关闭连接"""
        if self.conn and not self.conn.closed:
            self.conn.close()

if __name__ == "__main__":
    # 测试连接和初始化
    storage = CompetitorPGStorage()
    print("✓ 连接成功")
    storage.close()
