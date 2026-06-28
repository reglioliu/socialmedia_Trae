#!/usr/bin/env python3
"""
AI Agent 内容生产流水线 - 一键启动脚本
WorkBuddy 原生集成版本（豆包大模型驱动）
"""
import os
import sys
import subprocess
from datetime import datetime
from pathlib import Path

# 项目根目录
BASE_DIR = Path(__file__).parent
VENV_PYTHON = Path.home() / ".workbuddy/binaries/python/envs/default/bin/python"
PIPELINE_SCRIPT = BASE_DIR / ".workbuddy/skills/content_pipeline/pipeline.py"

def run_command(args):
    """执行命令并实时输出"""
    cmd = [str(VENV_PYTHON), str(PIPELINE_SCRIPT)] + args
    subprocess.run(cmd, cwd=BASE_DIR)

def print_banner():
    print("\n" + "=" * 60)
    print("🤖 AI Agent 内容生产流水线 v1.1（豆包大模型驱动）")
    print("📍 工作目录: " + str(BASE_DIR))
    print("📅 启动时间: " + datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    print("🧠 模型: doubao-seed-2.0-lite")
    print("=" * 60 + "\n")

def show_menu():
    print("请选择操作：\n")
    print("  [1] 🎯 生成选题池（推荐从这里开始）")
    print("  [2] 📐 生成内容大纲")
    print("  [3] ✍️  生成完整内容")
    print("  [4] 🚀 一键跑通完整流程")
    print("  [5] 📊 查看输出文件")
    print("  [0] ❌ 退出\n")
    choice = input("请输入选项 [0-5]: ").strip()
    return choice

def main():
    print_banner()
    
    # 检查venv环境
    if not VENV_PYTHON.exists():
        print("⚠️  正在初始化Python环境...")
        subprocess.run([
            "/Users/reglio/.workbuddy/binaries/python/versions/3.13.12/bin/python3",
            "-m", "venv",
            str(VENV_PYTHON.parent.parent)
        ])
        subprocess.run([str(VENV_PYTHON), "-m", "pip", "install", "requests"])
    
    while True:
        choice = show_menu()
        
        if choice == "1":
            count = input("\n生成多少个选题？(默认 10): ").strip()
            count = count if count.isdigit() else "10"
            niche = input("内容赛道？(默认 AI+人性成长): ").strip() or "AI+人性成长"
            run_command(["topic", count, niche])
        
        elif choice == "2":
            title = input("\n请输入选题标题: ").strip()
            if title:
                run_command(["outline", title])
            else:
                print("⚠️  请输入有效的选题标题")
        
        elif choice == "3":
            print("\n✍️  正在基于最新大纲生成内容...")
            run_command(["write"])
        
        elif choice == "4":
            print("\n🚀 启动完整流程...")
            topic = input("指定选题？(回车自动生成选题): ").strip()
            if topic:
                run_command(["run", topic])
            else:
                run_command(["run"])
        
        elif choice == "5":
            print("\n📁 输出目录结构:")
            subprocess.run(["tree", str(BASE_DIR / "output"), "-L", "2"])
            input("\n按回车继续...")
        
        elif choice == "0":
            print("\n👋 再见！")
            break
        
        else:
            print("\n❌ 无效选项，请重新选择")
        
        print("\n" + "-" * 60 + "\n")

if __name__ == "__main__":
    main()
