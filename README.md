# 软件工程 Skill 库（PDCA 版）

21 个按 **PDCA 戴明循环**组织的软件工程 skill，覆盖需求分析 → 设计 → 编码 → 测试 → 自动化全链路。每个 skill 的 P/D/C/A 四阶段都有交付物、模板和检查清单；C 阶段多 agent 分工检查；交付前独立终审。

## 仓库结构

| 目录 | 内容 |
| --- | --- |
| `skills/` | 21 个 skill 源码（`SKILL.md` + `references/` + `templates/`） |

> **模板位置说明**：所有模板一律放在各自 skill 的 `templates/` 目录下（P/D/C/A + 终审），检查清单位于各自 skill 的 `references/check-checklist.md`。仓库根目录不设集中模板库——集中库是早期遗留副本，与各 skill 内模板完全重复，已移除。
>
> **交付形态**：本仓库只存 skill 源码，不提供打包 zip。不设 `releases/` 目录。

## 安装

直接克隆仓库，把 `skills/` 下需要的 skill 目录复制到 `~/.codebuddy/skills/`：

```bash
git clone https://github.com/tangxiaowenwd/skills.git
cp -r skills/<skill-name> ~/.codebuddy/skills/

# 或全部安装
cp -r skills/* ~/.codebuddy/skills/
```

新开会话后 skill 即可被识别。

---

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
| **unit-testing** | 单测计划卡 | 测试代码 | 覆盖率报告 | 维护台账 | `f-final-review` | 35 条 |
| **integration-testing** | 集成计划卡 | 集成测试代码 + 联调记录 | 契约一致性验证报告 | 集成治理台账 | `f-final-review` | 33 条 |
| **system-testing** | 系统测试计划 | 执行记录 | 质量验证报告 | 准出决策单 | `f-final-review` | 39 条 |
| **test-plan-design** | 测试方案 | 用例集 | 评审报告 | 修订记录 | `f-final-review` | 54 条 |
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
P 计划：requirement-analysis → system-design / frontend / api / cli
D 执行：coding → automation-coding
C 检查：test-plan-design（含评审）→ unit / integration / system-testing → test-execution
A 改进：复盘 → 技术债/风险登记 → 下一轮需求输入
```

每个 skill 内部又跑自己的小 PDCA——大环套小环。

## 补充说明：产品问题清单

`test-execution` 的 `templates/product-issue-list.md` 承载**产品定义本身的问题**（需求缺失 / 歧义、规则冲突、设计缺陷、体验问题、文档错误、数据口径不一致），与 `defect-report.md`（实现与设计不符）分工明确。分不清时先登记产品问题清单，产品评审时定性。
