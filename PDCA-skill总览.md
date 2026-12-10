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
| **write-skills** | Skill 变更计划 | Skill 编写记录 | 规范校验报告 | 发布与迭代记录 | `f-final-review` | 30 条 |
| **feature-mapping** | 梳理计划 | 梳理记录 | 核对报告 | 功能梳理文档 | `f-final-review` | 27 条 |
| **unit-testing** | 单测计划卡 | 测试代码 | 覆盖率报告 | 维护台账 | `f-final-review` | 35 条 |
| **integration-testing** | 集成计划卡 | 集成测试代码 + 联调记录 | 契约一致性验证报告 | 集成治理台账 | `f-final-review` | 33 条 |
| **system-testing** | 系统测试计划 | 执行记录 | 质量验证报告 | 准出决策单 | `f-final-review` | 39 条 |
| **test-plan-design** | 测试方案 | 用例集 | 评审报告 | 修订记录 | `f-final-review` | 54 条 |
| **test-design** | 测试设计计划 | 五章设计文档 + 过程记录 | 四维验证报告 | 修订与反例沉淀 | `f-final-review` | 72 条 |
| **test-execution** | 执行计划卡 | 执行记录 + 缺陷单 | 测试报告 | 复盘记录 | `f-final-review` | 40 条 |
| **automation-coding** | 自动化计划卡 | 自动化代码 | 稳定性报告 | 维护台账 | `f-final-review` | 36 条 |

## 三道闸门

| 闸门 | 机制 | 落在哪 |
| --- | --- | --- |
| **产出约束** | 模板即契约：从模板复制，章节/列/字段不得增删改，未用模板视为未完成 | SKILL.md「Templates 与交付物审查」 |
| **检查分工** | C 阶段拆成完整性 / 一致性 / 可验收性三个独立检查员，并行跑，各自只带一个维度 | SKILL.md 工作流 C 节 + `check-checklist.md`「检查分工」 |
| **独立终审** | 交付前由未参与编写的 agent 审最终版，结论只有通过 / 有条件通过 / 打回 | `templates/f-final-review.md` |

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
