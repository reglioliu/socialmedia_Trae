---
id: WF-0001
name: 项目治理与架构重构
version: 1.0
category: 项目治理
keywords: ["架构重构", "目录设计", "规范制定", "流程设计"]
---

# 项目治理与架构重构工作流

## 适用场景
用户提出系统级架构调整、目录结构重构、规范机制制定类需求

## 前置条件
- 工作空间已存在
- 用户已明确表达重构意图

## 执行步骤（顺序执行）
1. 目录结构设计 → 创建目标目录结构
2. 主Agent编排设计 → 编写Orchestrator主Agent
3. 子Agent设计 → 编写各专项子Agent
4. 执行规范制定 → 编写Skills下的执行规范
5. 账本系统设计 → 创建2_ledgers下的三个账本
6. 系统规范编写 → 创建specs下的约束文档
7. 索引与说明 → 更新README.md
8. 历史文件归档 → 迁移旧文件到backup目录

## 交付清单
- 1_orchestration/agents/ - 主Agent + 子Agent
- 1_orchestration/skills/ - 执行规范
- 1_orchestration/workflows/ - 工作流库
- 2_ledgers/ - 三个账本文件
- specs/ - 系统约束与规范
- README.md - 项目说明

## 验收标准
- 目录结构完整，五个一级目录存在
- 主Agent包含四阶段生命周期定义
- 账本文件包含明确的字段定义
- 执行规范包含用户无感、最小确认等核心原则

## 后续可扩展方向
- 工作流自动注册机制
- 账本自动审计与修复
- 多工作空间同步机制
