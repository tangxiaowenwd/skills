---
name: write-skills
display_name: "Skill 编写与维护"
description: 元 skill——新增、修改、优化其他 skill 的规范。当用户要新建 skill、写一个 skill、创建 skill、修改 skill、优化 skill、改进现有 skill、重构 skill、按标准规范做 skill、检查 skill 是否规范时使用。固化本 skill 库的结构规范、PDCA 骨架、多 agent 检查、模板契约与独立终审，产出符合统一标准的 skill。本 skill 按 PDCA 循环运行，含 P/D/C/A 四阶段交付物与检查清单，C 阶段多子 agent 并行检查，所有交付物有模板，终审独立。
---

# Skill 编写与维护（Write Skills）

## 定位

本 skill 是**元 skill（meta-skill）**——用它来新增、修改、优化其他 skill，保证每个 skill 结构一致、PDCA 闭环、模板契约、检查独立。它把散落在 practice 中的规范固化为可执行流程，避免"每个 skill 写得不一样"。

- **输入**：新增需求（要覆盖的能力）、修改需求（现有 skill 的不足）、优化需求（结构 / 内容改进点）、现有 skill 文件。
- **输出**：符合统一标准的新 skill 或修改 / 优化后的 skill + 校验报告。
- **下游**：产出的 skill 交给使用者运行；其模板与 checklist 成为该 skill 质量闸门。

本 skill 按 PDCA 循环运行：先定变更方案（P），再编写 / 修改（D），多 agent 并行校验规范符合度（C），最后发布与迭代（A）。

## 核心原则

| 原则 | 含义 | 落地检查 |
| --- | --- | --- |
| **结构统一** | 所有 skill 同一骨架 | SKILL.md 章节齐全、顺序一致 |
| **PDCA 闭环** | 每阶段有交付物与模板 | 六列表格齐全、交付物有模板 |
| **模板即契约** | 交付物从模板生成 | 每个阶段都有对应模板 |
| **检查独立** | C 阶段多 agent、终审独立 | 三类检查员 + 独立终审 |
| **引用完整** | 引用的文件都存在 | 交叉引用校验通过 |
| **触发词清晰** | description 含触发场景 | 描述覆盖用户常见说法 |

## Skill 标准结构（必须遵守）

```
skill-name/
├── SKILL.md                    # 入口：frontmatter + 正文
├── references/                 # 参考知识（按需加载）
│   ├── 01-xxx.md ... 04-xxx.md # 专题知识
│   └── check-checklist.md      # PDCA 检查清单（必需）
└── templates/                  # 交付物模板
    ├── p-xxx.md                # P 阶段模板
    ├── d-xxx.md                # D 阶段模板
    ├── c-xxx.md                # C 阶段模板
    ├── a-xxx.md                # A 阶段模板
    └── f-final-review.md       # 终审模板（必需）
```

### SKILL.md 必备章节（顺序固定）

1. **YAML frontmatter**：`name`（目录名）、`display_name`（中文名）、`description`（含触发词 + 说明 PDCA）。
2. **定位**：输入 / 输出 / 下游 + "本 skill 按 PDCA 循环运行"。
3. **核心原则**：表格（原则 / 含义 / 落地检查）。
4. **PDCA 循环**：六列表格（阶段 / 目标 / 关键动作 / 交付物 / 模板 / 完成判定）。
5. **工作流**：P / D / C / A 各节，C 节含多 agent 分工表。
6. **References 路由**：任务 → 文件表。
7. **Templates 与交付物审查**：模板表 + 模板即契约 + 审查独立。
8. **关键规则**：要点列表。
9. **追溯衔接**：上下游关系与宏观 PDCA 位置。

## PDCA 循环

| 阶段 | 目标 | 关键动作 | 交付物 | 模板 | 完成判定 |
| --- | --- | --- | --- | --- | --- |
| **P 计划** | 定变更类型、范围与规范对齐点 | 1. 判定新增 / 修改 / 优化 2. 列目标结构与章节 3. 定参考与模板清单 4. 定验收标准 | Skill 变更计划 | templates/p-skill-plan.md | 变更类型明确；章节清单齐全；参考 / 模板清单完整；验收标准可判定 |
| **D 执行** | 按规范编写或修改 skill 文件 | 1. 写 SKILL.md 2. 写 references 3. 写 templates 4. 填写编写记录 | Skill 文件 + 编写记录 | templates/d-skill-draft.md | 结构符合标准；PDCA 六列齐全；每阶段有模板；无占位符 |
| **C 检查** | 多 agent 并行校验规范符合度 | 1. 结构完整性校验 2. PDCA / 模板合规校验 3. 交叉引用与触发词校验 | 规范校验报告 | templates/c-skill-verification.md + references/check-checklist.md | 三类校验通过；引用无缺失；触发词清晰；三方结论齐全 |
| **A 改进** | 发布、同步、迭代规范 | 1. 打包发布 2. 同步仓库 / 总览 3. 更新规范版本 4. 遗留转下轮 | 发布与迭代记录 | templates/a-skill-release.md | 已打包同步；总览已更新；规范有版本号；终审通过（templates/f-final-review.md） |

## 工作流

### P · 计划

1. **判定变更类型**：新增（全新 skill）/ 修改（修现有不足）/ 优化（结构或内容改进）。
2. **定目标结构**：按标准结构列出要产出的章节与文件。
3. **列参考与模板清单**：规划 references 专题与 P/D/C/A/终审模板。
4. **定验收标准**：写明结构、PDCA、模板、引用、触发词的判定条件。

- **输入**：变更需求、现有 skill（修改 / 优化时）。
- **交付物**：`templates/p-skill-plan.md`
- **退出条件**：check-checklist 的 P 节全部通过。

### D · 执行

1. **写 SKILL.md**：按固定章节顺序写全，frontmatter 三字段齐全。
2. **写 references**：专题知识 + `check-checklist.md`（P/D/C/A 四节 + 检查分工 + 终审 + 阶段门禁）。
3. **写 templates**：P/D/C/A 模板 + `f-final-review.md`。
4. **记录**：填写编写记录，说明每部分的决策。

> **编写纪律**：先接口后实现（先定章节结构再填内容）；模板的表格列一旦定义不得在交付时增删改；description 必须含用户常见触发说法。

- **输入**：P 阶段的变更计划。
- **交付物**：`templates/d-skill-draft.md`
- **退出条件**：check-checklist 的 D 节全部通过。

### C · 检查

> **多 agent 并行校验**，各带一个维度。

| 检查员 | 只负责 | 加载 |
| --- | --- | --- |
| 结构完整性检查员 | SKILL.md 九章节齐全、顺序正确、frontmatter 三字段 | 标准结构说明 + SKILL.md |
| PDCA / 模板合规检查员 | 六列表格齐全、C 节多 agent 分工、每阶段有模板、终审模板在 | SKILL.md + templates 目录 |
| 引用与触发词检查员 | SKILL.md 引用的文件都存在、description 含触发词与 PDCA | SKILL.md + 文件清单 |

汇总规则：三方并行、互不等待；任一检查员报缺失即 C 不通过，退回 D 补齐。

- **输入**：D 阶段的 skill 文件。
- **交付物**：`templates/c-skill-verification.md`
- **退出条件**：check-checklist 的 C 节全部通过；引用校验无缺失。

### A · 改进

1. 打包 skill（独立 zip），更新总包。
2. 同步到知识库 / 仓库，更新总览文档。
3. 规范升版本，写明生效日期。
4. 遗留项转下一轮。

- **输入**：C 阶段的校验报告。
- **交付物**：`templates/a-skill-release.md`
- **退出条件**：check-checklist 的 A 节全部通过；终审通过。

## References 路由

| 任务 | 文件 |
| --- | --- |
| Skill 结构规范与章节说明 | references/01-structure.md |
| PDCA 骨架与多 agent 检查设计 | references/02-pdca-skeleton.md |
| 命名、description 触发词与路由 | references/03-naming-and-triggers.md |
| 修改 / 优化现有 skill 的方法 | references/04-modify-optimize.md |
| PDCA 各阶段检查清单 | references/check-checklist.md |

## Templates 与交付物审查

| 模板 | 阶段 | 用途 |
| --- | --- | --- |
| templates/p-skill-plan.md | P | Skill 变更计划（类型 / 结构 / 清单 / 验收） |
| templates/d-skill-draft.md | D | Skill 编写记录（章节 / 决策） |
| templates/c-skill-verification.md | C | 规范校验报告（多 agent） |
| templates/a-skill-release.md | A | 发布与迭代记录 |
| templates/f-final-review.md | 终审 | 最终版交付物审查报告 |

**模板即契约（防止自由发挥）**

- 所有交付物必须**从对应模板复制生成**，不得另建结构。
- 模板的章节、表格列、字段顺序**不得增删改**；模板没有的字段不自行添加。
- 模板未覆盖的内容写进模板内的「补充说明」区，不得新起章节。
- 任一交付物未用模板生成，终审直接判为"自由发挥"并打回。

**审查独立**

- 终审由**未参与编写的独立 agent** 执行（另开子 agent，不带编写上下文），编写者不能自审。
- 结论只有三种：通过 / 有条件通过 / 打回。打回项整改后必须重新提交终审。

## 关键规则

- **先结构后内容**：先定章节骨架再填内容，避免边写边改结构。
- **description 必含触发词**：覆盖用户常见说法（含中英文），并说明按 PDCA 运行。
- **五模板齐全**：P/D/C/A + 终审，缺一不可。
- **checklist 必备**：每个 skill 必须有 `references/check-checklist.md`，含四节 + 检查分工 + 终审 + 门禁。
- **引用必校验**：SKILL.md 里引用的每个 reference / template 都要真实存在。
- **PDCA 闭环**：每阶段交付物必须有对应模板，C 阶段多 agent 并行校验，A 阶段留下下一轮输入。
- **模板即契约**：交付物一律从模板复制生成，字段不增删改。
- **审查独立**：终审由未参与编写的 agent 执行。

## 追溯衔接

write-skills 是维护整个 skill 库的元 skill：产出供所有 skill 使用，其结构规范（references/01）、PDCA 骨架（references/02）是本库所有 skill 的共同契约。每次用本 skill 新增 / 修改 / 优化 skill，都应同步更新总览与规范版本。在跨 skill 的宏观 PDCA 中，本 skill 属于体系自身的 A 阶段（改进与演进）。
