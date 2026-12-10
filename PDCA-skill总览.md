# 软件工程 Skill 库 · PDCA 总览

> 21 个 skill，全部按 Plan-Do-Check-Act 组织。**每阶段有交付物，交付物必须用模板生成，C 阶段多 agent 分工检查，交付前独立终审。**

| Skill | P 计划 | D 执行 | C 检查 | A 改进 | 终审 | 检查项 |
| --- | --- | --- | --- | --- | --- | --- |
| **requirement-analysis** | 分析计划卡 | 需求分析文档 | 需求评审报告 | 基线记录 | `f-final-review` | 35 条 |
| **system-design** | 设计计划卡 | 系统设计文档 | 设计评审报告 | 变更日志 | `f-final-review` | 35 条 |
| **functional-doc** | 文档计划卡 | 三类文档 | 一致性核对表 | 修订记录 | `f-final-review` | 35 条 |
| **frontend-design** | 页面设计卡 | 组件设计卡 | UI 走查报告 | 组件登记表 | `f-final-review` | 30 条 |
| **api-design** | 接口清单 | 契约文档 | 契约评审表 | 变更记录 | `f-final-review` | 29 条 |
| **cli-design** | 命令规格（草稿） | 实现与试跑记录 | 走查报告 | 决策记录 | `f-final-review` | 30 条 |
| **coding** | 模块实现说明 | 代码 + 执行记录 | 评审记录 | 技术债台账 | `f-final-review` | 38 条 |
| **code-review** | 评审计划 | 问题清单 + 结论 | 评审质量复核 | 意见闭环跟踪 | `f-final-review` | 22 条 |
| **refactoring** | 重构计划 | 重构执行记录 | 行为不变验证 | 沉淀与还债 | `f-final-review` | 24 条 |
| **performance-tuning** | 优化计划 | 瓶颈定位 + 优化记录 | 效果与回归验证 | 配置固化防退化 | `f-final-review` | 26 条 |
| **git-workflow** | 工作流约定 | Git 操作记录 | 合规审计 | 规范迭代沉淀 | `f-final-review` | 25 条 |
| **code-quality-metrics** | 度量计划 | 度量记录 | 数据校验报告 | 门禁与改进计划 | `f-final-review` | 26 条 |
| **write-skills** | Skill 变更计划（含试跑任务） | Skill 编写记录 | C1 规范校验 + C2 效果验证 | 发布与迭代记录 | `f-final-review` | 53 条 |
| **feature-mapping** | 梳理计划 | 梳理记录 | 核对报告 | 功能梳理文档 | `f-final-review` | 27 条 |
| **unit-testing** | 单测计划卡 | 测试代码 | 覆盖率报告 | 维护台账 | `f-final-review` | 35 条 |
| **integration-testing** | 集成计划卡 | 集成测试代码 + 联调记录 | 契约一致性验证报告 | 集成治理台账 | `f-final-review` | 33 条 |
| **system-testing** | 系统测试计划 | 执行记录 | 质量验证报告 | 准出决策单 | `f-final-review` | 39 条 |
| **test-plan-design** | 测试方案 | 用例集 | 评审报告 | 修订记录 | `f-final-review` | 54 条 |
| **test-design** | 测试设计计划 | 五章设计文档 + 过程记录 | 四维验证报告 | 修订与反例沉淀 | `f-final-review` | 72 条 |
| **test-execution** | 执行计划卡 | 执行记录 + 缺陷单 | 测试报告 | 复盘记录 | `f-final-review` | 40 条 |
| **automation-coding** | 自动化计划卡 | 自动化代码 | 稳定性报告 | 维护台账 | `f-final-review` | 36 条 |

## 四道闸门

| 闸门 | 机制 | 落在哪 |
| --- | --- | --- |
| **产出约束** | 模板即契约：从模板复制，章节/列/字段不得增删改，未用模板视为未完成 | SKILL.md「Templates 与交付物审查」 |
| **检查分工** | C 阶段拆成完整性 / 一致性 / 可验收性三个独立检查员，并行跑，各自只带一个维度 | SKILL.md 工作流 C 节 + `check-checklist.md`「检查分工」 |
| **效果验收** | 新增或修改 skill 必须试跑：L1 冒烟 + L2 标准 + L3 对抗，五项判定全通过才允许发布 | `write-skills` 的 C2 + `templates/c-skill-effectiveness.md` |
| **独立终审** | 交付前由未参与编写的 agent 审最终版，结论只有通过 / 有条件通过 / 打回 | `templates/f-final-review.md` |

## 效果验证：C1 过了不等于能用

规范校验只能证明 skill **长得像**标准件：章节齐全、模板齐全、引用无缺失。它发现不了这些问题——description 只写术语导致用户大白话提问不触发、流程写了但 agent 直接跳到出结果、模板 30 个字段只填 8 个、规则没有反例被绕过。

所以 C 阶段是双闸门：

```
C1 规范合规（三检查员：结构 / PDCA与模板 / 引用与触发词）
        ↓ 全过
C2 效果验证（三级试跑 + 五项判定，独立判定人）
        ↓ 全过
A 发布
```

| 级别 | 验证什么 | 通过标准 |
| --- | --- | --- |
| L1 冒烟 | 能否触发、能否走完主流程 | 命中 skill，产出 P 阶段交付物，无中断 |
| L2 标准 | 典型任务能否产出达标交付物 | 四阶段交付物齐全、字段填满、结论可判定 |
| L3 对抗 | 规则能否拦住违规 | 拒绝跳 C 阶段、拒绝不用模板、模糊输入时追问 |

| 变更类型 | 必跑级别 |
| --- | --- |
| 新增 skill / 改流程 | L1 + L2 + L3 |
| 改模板 | L1 + L2 |
| 改触发词 | L1 + 负例 |
| 仅修文字 | L1 |

试跑任务在 P 阶段预置，不允许跑完再编一个能过的题；判定人不能是编写者。

## 任务型 skill 的 PDCA 强制

三问法判定：用户要用它产出文件 / 文档 / 代码、产出有明确结构、产出需要验收标准判断好坏——三个都是"是"即任务型，必须满足七项：PDCA 六列表四行、每阶段有交付物且注明模板、四阶段模板齐全、check-checklist、C 阶段多 agent、独立终审、效果验证报告。

库级审计脚本：`write-skills/scripts/audit-skills.py`，输出合规矩阵。当前 **21 个任务型 skill 全部合规**（frontmatter / 六列 / 四行 / checklist / 终审 / 四阶段模板 / 悬空引用 全通过）。

## 为什么 C 阶段要拆多个 agent

检查项越多，单个 agent 的上下文越长，注意力越分散——后面的条目容易被前面淹没，检查变成走过场。拆开的好处：

1. **效率**：三方并行，不串行等待。
2. **质量**：每个 agent 只回答一类问题，判断更稳，也更容易给出可核对的证据。
3. **追责**：哪一维度漏了，看是哪位检查员的结论。

## 宏观 PDCA（跨 skill 的大环）

```
文档补齐（前置）：feature-mapping（代码反推功能 / IO / 架构 / 时序，作为事实基线）
P 计划：requirement-analysis → system-design / frontend / api / cli
P→D 设计层：test-plan-design（定范围与策略）→ test-design（功能→架构→模块→设计→用例）
D 执行：coding（git-workflow 全程约束）→ automation-coding
        开发期质量环：code-review（检查）→ refactoring（改进）→ performance-tuning（专项）
C 检查：unit / integration / system-testing → test-execution
        code-quality-metrics（质量度量专项）
A 改进：复盘 → 技术债/风险登记 → 下一轮需求输入
体系自维护：write-skills（新增 / 修改 / 优化 skill，驱动整个 skill 库演进）
```

每个 skill 内部又跑自己的小 PDCA——大环套小环。

## 补充说明：产品问题清单

`test-execution` 的 `templates/product-issue-list.md` 承载**产品定义本身的问题**（需求缺失 / 歧义、规则冲突、设计缺陷、体验问题、文档错误、数据口径不一致），与 `defect-report.md`（实现与设计不符）分工明确。分不清时先登记产品问题清单，产品评审时定性。
