#!/usr/bin/env python3
"""
命名规范检查工具
检查项目中所有文件和目录是否符合 snake_case 规范
"""
import os
import re
import sys

def is_snake_case(name):
    """检查是否为有效的 snake_case 命名"""
    pattern = r'^[a-z0-9_]+$'
    return re.match(pattern, name) is not None

def check_directory(path, exceptions=None):
    """递归检查目录"""
    if exceptions is None:
        exceptions = {'.git', '.workbuddy', '__pycache__', 'venv', 'node_modules', '0_自媒体_内容创作', 'Agent_MMcontent_workflow'}
    
    violations = []
    
    for root, dirs, files in os.walk(path):
        # 跳过例外目录
        dirs[:] = [d for d in dirs if d not in exceptions]
        
        # 检查目录
        for d in dirs:
            if not is_snake_case(d) and d not in exceptions:
                violations.append(('目录', os.path.join(root, d)))
        
        # 检查文件（排除特殊文件）
        for f in files:
            name, ext = os.path.splitext(f)
            if ext in {'.py', '.sh', '.yaml', '.json', '.md'}:
                # 例外规则:
                # 1. 根目录特殊文件
                # 2. output/ 目录下的自动生成文件（带时间戳）
                # 3. docs/ 目录下的中文文档名
                if f not in {'README.md', '.gitignore', '.env.example', '文件治理架构规划.md'}:
                    # 检查是否在 output/ 目录下（自动生成文件有特殊命名规则）
                    if 'output/' not in root and 'docs/' not in root:
                        if not is_snake_case(name):
                            violations.append(('文件', os.path.join(root, f)))
    
    return violations

if __name__ == '__main__':
    project_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    violations = check_directory(project_root)
    
    if violations:
        print("发现命名规范违规:")
        for typ, path in violations:
            print(f"  [{typ}] {path}")
        sys.exit(1)
    else:
        print("所有文件和目录命名符合规范!")
        sys.exit(0)
