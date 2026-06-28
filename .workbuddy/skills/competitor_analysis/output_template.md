# 竞对账号分析报告

**生成时间**: {{generation_time}}  
**分析账号数**: {{total_accounts}}  

---

## 🏆 Top 10 最值得关注竞对

| 排名 | 平台 | 账号名称 | 粉丝数 | 互动率 | 总分 | 核心发现 |
|------|------|----------|--------|--------|------|----------|
{% for account in top_accounts %}
| {{loop.index}} | {{account.platform}} | {{account.account_name}} | {{account.fans_count}} | {{account.interaction_rate}} | {{account.overall_score}} | {{account.key_findings[:60]}} |
{% endfor %}

---

## 📊 各账号详细分析

{% for account in sorted_accounts %}
### {{loop.index}}. {{account.platform}} @ {{account.account_name}}

- **粉丝数**: {{account.fans_count}}
- **平均互动**: {{account.avg_interaction}}
- **互动率**: {{account.interaction_rate_percent}}
- **周更频率**: {{account.update_frequency_per_week}}
- **综合评分**: {{account.overall_score}}/5.0

**核心发现**: {{account.key_findings}}

{% if account.content_categories %}
**主要内容板块**: {{', '.join(account.content_categories)}}
{% endif %}

{% if account.operation_tactics %}
**运营策略观察**:
{% for tactic, value in account.operation_tactics.items() %}
- {{tactic}}: {{value}}
{% endfor %}
{% endif %}

{% if account.hot_posts %}
**爆款内容**:
{% for post in account.hot_posts[:5] %}
- {{post}}
{% endfor %}
{% endif %}

---

{% endfor %}

## 💡 分析总结与选题建议

{% if category_counts %}
**热门内容方向排行**（竞对多次提及）:

{% for cat, cnt in category_counts.most_common(10) %}
- {{cat}}: {{cnt}}次提及
{% endfor %}

{% endif %}

## 📋 后续行动建议

1. 优先研究Top 5竞对的内容结构和运营策略
2. 从爆款内容中提取选题，做差异化改编
3. 每周增量补充5-10个新竞对，持续更新分析
4. 验证方向正确后，再考虑开发爬虫全自动化
