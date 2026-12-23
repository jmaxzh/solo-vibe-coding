---
description: Standard feature implemented and accepted when the user names the skill.
tags: [task]
runs: 3
timeout_seconds: 2400
---

用 solo vibe coding 给这个项目实现“待办事项增加截止日期和逾期筛选”，命令行约定如下：

- `todo add <title> --due YYYY-MM-DD` 添加带截止日期的待办；
- `todo list --overdue` 只列出截止日期早于今天且未完成的待办；
- 没有截止日期的待办永远不算逾期。

在 `test/` 下为新行为补充自动化测试，完成后运行测试。
