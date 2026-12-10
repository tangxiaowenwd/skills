# 提交信息规范（Conventional Commits）

## 格式

```
<type>[optional scope]: <description>

[optional body]

[optional footer(s)]
```

- **type**：提交类型（必填）
- **scope**：影响范围（可选）
- **description**：简短描述（必填）
- **body**：详细说明（可选）
- **footer**：关联编号、破坏性变更说明（按需）

## 常用 type

| type | 含义 |
| --- | --- |
| `feat` | 新功能 |
| `fix` | 修复 bug |
| `refactor` | 重构（不改行为） |
| `perf` | 性能优化 |
| `test` | 测试相关 |
| `docs` | 文档 |
| `chore` | 构建 / 工具 / 依赖等杂项 |
| `style` | 格式调整（不改逻辑） |
| `revert` | 回滚 |

## 描述（description）规则

- 动词开头，用现在时："add" 而非 "added" / "adds"（团队统一即可）。
- 简短（建议 < 50 字符），不加句号。
- 说清"做了什么"，不是"改了哪些文件"。

## 正文（body）规则

- 说明**为什么**改，而非重复描述改了什么。
- 对比新旧行为，说明动机与背景。
- 每行不超过一定长度（团队约定）。

## footer 与关联编号

- 关联需求 / 设计 / 缺陷：`Refs: REQ-123`、`Refs: UC-12`、`Closes: BUG-88`。
- 破坏性变更：`BREAKING CHANGE: <说明>`。

## 示例

```
feat(task-board): add context menu for task cards

Add right-click context menu with edit/delete/assign actions
to support quick task management on the board.

Refs: UC-12
```

```
fix(sdk): add timeout to tool execution

Tool execution could hang indefinitely. Add 300s timeout
and return a clear message on expiry.

Closes: BUG-88
```

## 提交纪律

- **原子提交**：一次提交只做一件事；混合功能与重构要拆分。
- **不提交**：调试代码、临时注释、生成物、密钥、大二进制。
- **提交前自检**：diff 是否只包含预期改动？是否有敏感信息？
- **改写历史**：仅在自己的未推送分支上 rebase / amend；已推送的共享历史禁止强推改写。
