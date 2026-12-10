# Skill 结构规范与章节说明

## 目录结构

```
skill-name/
├── SKILL.md
├── references/
│   ├── 01-xxx.md
│   ├── 02-xxx.md
│   ├── 03-xxx.md
│   ├── 04-xxx.md
│   ├── 05-effectiveness-validation.md  # 含效果验证时
│   └── check-checklist.md   # 必需
├── templates/
│   ├── p-xxx.md             # P 阶段
│   ├── d-xxx.md             # D 阶段
│   ├── c-xxx-verification.md # C1 规范合规
│   ├── c-xxx-effectiveness.md# C2 效果验证
│   ├── a-xxx.md             # A 阶段
│   └── f-final-review.md    # 终审，必需
└── scripts/                 # 可选，审计 / 校验脚本
    └── audit-skills.py
```

- 目录名即 `name`，用小写中划线命名。
- references 专题按需（通常 3-5 份），`check-checklist.md` 必需。
- templates 至少 6 份（P/D/C1/C2/A/终审）。

### 模板命名

两种命名都接受，但必须能看出所属阶段：

| 方式 | 示例 | 适用 |
| --- | --- | --- |
| 阶段前缀 | `p-skill-plan.md`、`c-skill-effectiveness.md` | 推荐，新 skill 一律用这种 |
| 语义化名 + 模板表标注阶段 | `test-plan-template.md`（P）、`test-report.md`（C） | 仅限早期已有 skill，避免大规模重命名破坏引用 |

语义化名的 skill，其 SKILL.md 的模板表"阶段"列必须一一标清，审计脚本按该列判定。新建 skill 不得再用语义化名。

## SKILL.md 九章节（顺序固定）

### 1. YAML frontmatter

```
---
name: skill-name
display_name: "中文名"
description: 触发场景 + 能力说明 + "本 skill 按 PDCA 循环运行..."
---
```

- `name` 与目录名一致。
- `display_name` 中文，便于识别。
- `description` 是最长的一项：列用户常见说法（中英文触发词），说明上下游与 PDCA。

### 2. 定位

三段式：**输入 / 输出 / 下游**，结尾固定句"本 skill 按 PDCA 循环运行：先…（P），再…（D），…（C），最后…（A）。"

### 3. 核心原则

表格三列：原则 / 含义 / 落地检查。5-8 条。

### 4. PDCA 循环

六列表格：阶段 / 目标 / 关键动作 / 交付物 / 模板 / 完成判定。四行（P/D/C/A）。

### 5. 工作流

P / D / C / A 四节，每节：
- 编号步骤
- 输入 / 交付物 / 退出条件
- **C 节必须是双闸门**：C1 规范合规（三检查员：结构 / PDCA与模板 / 引用与触发词）+ C2 效果验证（三级试跑 + 五项判定 + 独立判定人）
- C 节必须有四类检查员分工表（检查员 / 只负责 / 加载）+ 汇总规则
- C 节必须写明"只过 C1 不放行"

### 6. References 路由

两列表：任务 / 文件。列出全部 references。

### 7. Templates 与交付物审查

- 模板表（模板 / 阶段 / 用途）
- **模板即契约** 小节（4 条）
- **审查独立** 小节（2 条）

### 8. 关键规则

要点列表，8-10 条，含 PDCA / 模板契约 / 审查独立三条必写。

### 9. 追溯衔接

一段话：上游消费谁、下游产出给谁、宏观 PDCA 的位置。

## 章节顺序不可打乱

九章节顺序是团队协作的共同约定，打乱会增加认知成本。新增内容写进对应章节内部，不新起章节。
