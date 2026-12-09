# 组件登记表

> 用途：登记 A 阶段通过走查的新增组件，记录版本、复用边界与设计 token 沉淀，并把未通过项转为下一轮输入，形成改进闭环。
> 何时填：A 阶段沉淀与复用时，C 阶段走查通过或偏差已归因后。
> 谁填：前端设计负责人主填，组件库维护人会签。

## 登记批次信息

| 项 | 内容 |
| --- | --- |
| 登记批次 | REG-2026-014 |
| 来源走查报告 | templates/c-ui-review.md · UI-REV-2026-014 |
| 登记日期 | 2026-12-10 |
| 登记人 | 前端设计负责人 李伟 |
| 目标组件库版本 | v2.4 |

## 入库组件清单

| 组件名称 | 层级 | 类型 | 版本 | 来源页面 | 依赖接口 | 是否含四态 | data-testid 数量 | 判定 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| GoodsRow | 分子 | 业务组件 | 1.0.0 | 订单详情页 | GET /api/v1/orders/{id} | 是 | 4 | 入库 |
| AmountSummary | 组织 | 业务组件 | 1.0.0 | 订单详情页 | GET /api/v1/orders/{id} | 是 | 3 | 入库 |
| StatusBadge | 原子 | 通用组件 | 2.1.0 | 订单详情页 | 无 | 不适用 | 1 | 入库 |

## 复用边界

| 组件名称 | 可复用场景 | 不可复用场景 | 入参约束 | 维护人 |
| --- | --- | --- | --- | --- |
| GoodsRow | 订单、购物车、售后单的商品行展示 | 不包含编辑行为，编辑请用 GoodsEditor | status 仅接受 PAID/PENDING/CANCELED | 李伟 |
| AmountSummary | 金额合计展示，单位分 | 不处理优惠计算，计算由后端返回 | amount 为整数分，币种固定 CNY | 李伟 |
| StatusBadge | 状态枚举到视觉标签的映射 | 不承载业务动作，仅展示 | status 必须在已知枚举内 | 王芳 |

## 版本与变更

| 组件名称 | 版本 | 变更内容 | 兼容性 | 生效日期 |
| --- | --- | --- | --- | --- |
| GoodsRow | 1.0.0 | 首次入库，支持四态与骨架屏 | 新增，无历史兼容负担 | 2026-12-10 |
| AmountSummary | 1.0.0 | 首次入库，金额格式化独立封装 | 新增，无历史兼容负担 | 2026-12-10 |
| StatusBadge | 2.1.0 | 新增 CANCELED 状态配色 | 向后兼容，旧枚举显示不变 | 2026-12-10 |

## 设计 token 沉淀

| token 名称 | 类别 | 取值 | 适用组件 | 来源 |
| --- | --- | --- | --- | --- |
| color-status-canceled | 颜色 | #9CA3AF | StatusBadge | 走查 DEV-02 整改 |
| skeleton-block-height | 尺寸 | 64px | GoodsRow | 走查 DEV-02 整改 |
| amount-font-feature | 排版 | tabular-nums | AmountSummary | P 阶段性能走查 |

## 规范更新记录

| 规范文件 | 更新条目 | 原因 | 日期 |
| --- | --- | --- | --- |
| references/02-components.md | 新增业务组件入库判定标准 | 本批次 GoodsRow 入库需要统一标准 | 2026-12-10 |
| references/04-interaction.md | 补充骨架屏尺寸与实卡一致要求 | 走查 DEV-02 暴露方案缺口 | 2026-12-10 |

## 遗留项与下一轮输入

| 编号 | 来源走查项 | 遗留问题 | 归因分类 | 下一轮输入 |
| --- | --- | --- | --- | --- |
| DEV-01 | c-ui-review.md DEV-01 | 错误态未展示 traceId | 执行问题 | 下轮组件卡补充 traceId 展示字段 |
| DEV-02 | c-ui-review.md DEV-02 | 骨架屏高度与实卡不一致 | 方案问题 | 下轮页面卡补充骨架屏尺寸约定 |

## 完整填写示例

2026-12-10 的 REG-2026-014 批次依据 UI-REV-2026-014 走查报告完成登记。GoodsRow、AmountSummary、StatusBadge 三个组件入库到组件库 v2.4，其中 GoodsRow 与 AmountSummary 为首次入库的 1.0.0，StatusBadge 升级到 2.1.0 并新增 CANCELED 配色且向后兼容。复用边界明确了 GoodsRow 不含编辑行为、AmountSummary 不处理优惠计算，避免误用。设计 token 沉淀了 color-status-canceled、skeleton-block-height、amount-font-feature 三项，其中 skeleton-block-height 与 references/04-interaction.md 的规范更新共同整改走查 DEV-02。遗留项 DEV-01 归因为执行问题，下一轮在组件卡补充 traceId 展示字段；DEV-02 归因为方案问题，下一轮在页面卡补充骨架屏尺寸约定。两项均已转为明确输入，不作搁置。

## 签署

| 角色 | 姓名 | 日期 | 结论 |
| --- | --- | --- | --- |
| 前端设计负责人 | 李伟 | 2026-12-10 | 登记完成 |
| 组件库维护人 | 王芳 | 2026-12-10 | 入库通过 |
