# 单元测试计划卡

> 用途：在写测试前锁定被测单元、场景清单、覆盖目标与替身边界，作为 C 阶段检查的验收依据。
> 何时填：拿到 coding 产出的模块后、编写第一个用例之前。
> 谁填：测试用例设计者（开发者）；Tech Lead 在 C 阶段复核。
> 说明：本文为完整填写示例，照此格式与字段填写本次实际内容，示例值需替换为本轮真实数据。

## 基本信息

| 字段 | 填写要求 | 示例 |
| --- | --- | --- |
| 计划编号 | 日期 + 模块缩写 | UT-PLAN-20261210-ORD |
| 被测模块 | 文件 / 包路径 | order/discount.go |
| 关联设计条目 | 详细设计编号 / R 编号 | DD-ORD-014 / R-ORD-022 |
| 计划人 | 姓名 | 陈晨 |
| 计划日期 | YYYY-MM-DD | 2026-12-10 |

## 被测单元与契约

| 单元 | 输入 | 输出 | 副作用 | 外部依赖 |
| --- | --- | --- | --- | --- |
| Calculate(ctx, user, items) | VIP 用户 + 2 件商品 | 折后金额 + 规则编号 R-ORD-022 | 无 | DiscountClient、Clock |
| Calculate(ctx, user, items) | 空 items 列表 | 错误码 ERR_EMPTY_ITEMS | 无 | 无 |
| Calculate(ctx, user, items) | 下游调用超时 | 错误码 ERR_DOWNSTREAM_TIMEOUT | 无 | DiscountClient |

## 场景清单

| 编号 | 被测单元 | 场景 | 类型 | 输入要点 | 预期 | 替身 |
| --- | --- | --- | --- | --- | --- | --- |
| TC-01 | Calculate | VIP 用户购买 2 件商品享受 9 折 | 正常 | level=VIP, items=2 | amount=180, rule=R-ORD-022 | fake DiscountClient |
| TC-02 | Calculate | items 为空列表返回错误 | 边界 | items=0 | ERR_EMPTY_ITEMS | 无 |
| TC-03 | Calculate | 金额恰好等于免邮门槛 | 边界 | amount=99.00 | 免邮标记为真 | stub Clock |
| TC-04 | Calculate | 下游 500ms 未响应触发超时 | 异常 | 模拟超时 | ERR_DOWNSTREAM_TIMEOUT | stub DiscountClient |
| TC-05 | Calculate | 取消 ctx 后立即返回取消错误 | 异常 | ctx 已取消 | context canceled | 无 |

## 覆盖目标

| 指标 | 目标 | 检查方式 | 关联条目 |
| --- | --- | --- | --- |
| 行覆盖 | ≥ 80% | coverage.out 报告 | Q-06 |
| 分支覆盖 | ≥ 70% | coverage.out 报告 | Q-06 |
| 关键业务分支 | 100% | R-ORD-022 的 3 个判定分支 | R-ORD-022 |
| 变异检查 | 存活变异体数为 0 或均为等价变异 | 变异测试报告 | C 阶段检查项 |

## 替身边界

| 依赖 | 替身类型 | 选择理由 | 禁止做法 |
| --- | --- | --- | --- |
| DiscountClient | fake | 需验证传入的用户等级与商品数量 | 不连真实下游服务 |
| Clock | stub | 固定时间以验证免邮门槛边界 | 不用 sleep 等待时间流逝 |

## 用例设计方法

| 场景组 | 方法 | 依据 |
| --- | --- | --- |
| TC-01、TC-02 | 等价类划分 | VIP 与普通用户、空与非空商品列表 |
| TC-03 | 边界值分析 | 免邮门槛 99.00 的等于边界 |
| TC-04、TC-05 | 场景法 | 超时与取消异常流 |

## 验收标准

| 标准 | 判定方式 | 通过条件 |
| --- | --- | --- |
| 覆盖率达标 | 读取 coverage.out | 行覆盖 ≥ 80% 且分支覆盖 ≥ 70% |
| 关键分支全覆盖 | 逐条核对 R-ORD-022 分支 | 3 个分支均被执行且断言 |
| 断言有效 | 检查每个用例的 Assert 段 | 无空断言、无断言私有状态 |
| 变异检查通过 | 读取变异测试报告 | 存活变异体数为 0 或全部标注等价原因 |

计划确认：被测单元、场景、覆盖目标与替身边界均已填写，C 阶段可逐条判定。
