# 命名、description 触发词与路由

## 命名

| 项 | 规则 | 示例 |
| --- | --- | --- |
| 目录名 / name | 小写中划线，动宾或名词短语 | code-review、performance-tuning |
| display_name | 中文简称 | 代码评审、性能优化 |
| 文件名 | 小写中划线，编号前缀（references 专题） | 01-principles.md |

专题编号从 01 开始，最后是 `check-checklist.md`（不编号）。

## description 写法

description 是 skill 被发现的关键。必须包含三类内容：

1. **触发场景**：用户会怎么说。列常见说法，中英文都要覆盖。
   - 例：`当用户要重构、重构代码、改善代码结构、消除坏味道、提取函数、代码整洁时使用`
2. **能力说明**：这个 skill 做什么、上下游是什么。
   - 例：`在不改变外部行为的前提下改善内部结构，由 coding / code-review 的问题驱动`
3. **PDCA 声明**：固定句式。
   - 例：`本 skill 按 PDCA 循环运行，含 P/D/C/A 四阶段交付物与检查清单，C 阶段多子 agent 并行检查，所有交付物有模板，终审独立`

### 触发词覆盖检查

| 检查点 | 要求 |
| --- | --- |
| 中文常见说法 | 至少 5 个 |
| 英文术语 | 覆盖（如 code review、refactoring、profiling） |
| 上下游 skill 名 | 提及（便于理解衔接） |
| PDCA 声明 | 必须有 |

触发词宁多勿少——漏掉一个用户常用说法，skill 就不会被触发。

## References 路由写法

两列表：任务 / 文件。任务用用户视角的动作描述，不用文件名当任务。

| 任务 | 文件 |
| --- | --- |
| 命名 / 格式 / 注释 / 风格 | references/01-standards.md |
| PDCA 各阶段检查清单 | references/check-checklist.md |

路由要覆盖全部 references 文件，无遗漏、无多余。

## Templates 审查小节

固定包含两个加粗小节：

**模板即契约（防止自由发挥）**：4 条——从模板复制、章节列不得增删改、补充写进补充说明区、未用模板判自由发挥打回。

**审查独立**：2 条——终审由独立 agent 执行、结论三种。
