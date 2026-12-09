# 实现与试跑记录

> 用途：在 D 阶段把命令规格草稿定稿为参数、输出与退出码契约，并通过真实场景试跑验证输出可解析、退出码可判断，作为 C 阶段走查的输入。
> 何时填：D 阶段规格定稿与试跑时，命令规格草稿完成后、进入可用性走查前。
> 谁填：CLI 设计负责人主填，实现工程师与测试代表会签。

## 试跑批次信息

| 项 | 内容 |
| --- | --- |
| 记录编号 | CLI-IMP-2026-003 |
| 工具名称 | devtool |
| 来源规格 | templates/command-spec.md · deploy 命令组 |
| 试跑环境 | Ubuntu 22.04，devtool v1.2.0-rc1 |
| 试跑日期 | 2026-12-10 |
| 记录人 | CLI 设计负责人 周航 |

## 命令实现映射

| 命令 | 实现模块 | 位置参数 | 关键选项 | 输出模式 | 退出码集合 |
| --- | --- | --- | --- | --- | --- |
| devtool deploy | cmd/deploy.go | app | --env、--dry-run、--yes、--json | 表格 / JSON | 0、2、3、5 |
| devtool status | cmd/status.go | app | --env、--json、--quiet | 表格 / JSON | 0、2、5 |
| devtool rollback | cmd/rollback.go | app、version | --env、--yes、--json | 表格 / JSON | 0、2、3、5 |

## 输出与退出码定稿

| 项 | 约定 | 验证方式 |
| --- | --- | --- |
| 默认输出 | 人类可读表格，含环境与应用名 | 人工目视 |
| `--json` 输出 | 单层 JSON 对象，字段 app、env、status、code | jq 解析 |
| stdout | 仅数据，不含日志与进度 | 重定向到文件后解析 |
| stderr | 日志、进度、错误信息 | 重定向后检查为空合法 |
| 退出码 0 | 成功 | 脚本 `echo $?` 判定 |
| 退出码 2 | 参数错误 | 缺参命令验证 |
| 退出码 3 | 权限不足 | 无权限账号验证 |
| 退出码 5 | 依赖不可用 | 断开部署服务验证 |

## 真实场景试跑记录

| 编号 | 命令 | 场景 | stdout | stderr | 退出码 | 判定 |
| --- | --- | --- | --- | --- | --- | --- |
| RUN-01 | devtool deploy myapp --env prod --dry-run | 预览不执行 | 预览表格 3 行 | 空 | 0 | 通过 |
| RUN-02 | devtool deploy myapp --env prod --json -y | 脚本调用 | JSON 对象含 status=success | 空 | 0 | 通过 |
| RUN-03 | devtool deploy --env prod | 缺少 app 参数 | 空 | 错误信息含缺少位置参数 | 2 | 通过 |
| RUN-04 | devtool status myapp --env prod --json | 查询状态 | JSON 对象含 status=running | 空 | 0 | 通过 |
| RUN-05 | devtool deploy myapp --env prod | 无权限账号 | 空 | 错误信息含权限不足且给授权指引 | 3 | 通过 |
| RUN-06 | devtool rollback myapp v1.1.0 --env prod -y | 回滚到指定版本 | 表格显示新版本 v1.1.0 | 进度日志两行 | 0 | 通过 |
| RUN-07 | devtool deploy myapp --env prod -y | 部署服务不可用 | 空 | 错误信息含服务地址与重试建议 | 5 | 通过 |

## stdout / stderr 分离验证

| 命令 | stdout 重定向文件 | stderr 重定向文件 | 分离判定 | 证据 |
| --- | --- | --- | --- | --- |
| RUN-02 | out-02.txt 仅含 JSON | err-02.txt 为空 | 通过 | out-02.txt 经 jq 解析成功 |
| RUN-03 | out-03.txt 为空 | err-03.txt 含错误说明 | 通过 | 管道 `2>/dev/null` 后无输出 |
| RUN-05 | out-05.txt 为空 | err-05.txt 含授权指引 | 通过 | 脚本按退出码 3 分支成功 |

## `--json` 解析验证

| 命令 | JSON 字段 | 解析工具 | 解析结果 | 判定 |
| --- | --- | --- | --- | --- |
| RUN-02 | app、env、status、code | jq 1.6 | 四个字段均可读取 | 通过 |
| RUN-04 | app、env、status、version | jq 1.6 | 四个字段均可读取 | 通过 |
| RUN-07 | app、env、status、code | jq 1.6 | 错误码字段稳定为 5 | 通过 |

## golden 文件登记

| 命令 | golden 文件 | 涵盖场景 | 比对方式 | 判定 |
| --- | --- | --- | --- | --- |
| devtool deploy | testdata/golden/deploy-dryrun.txt | RUN-01 预览输出 | 逐字节比对 | 通过 |
| devtool status | testdata/golden/status-json.txt | RUN-04 JSON 输出 | 逐字节比对 | 通过 |
| devtool deploy | testdata/golden/deploy-noarg.txt | RUN-03 错误输出 | 逐字节比对 | 通过 |

## 偏差记录

| 编号 | 问题描述 | 归因分类 | 关联阶段 | 下一轮动作 |
| --- | --- | --- | --- | --- |
| DEV-01 | RUN-06 进度日志进入 stdout | 执行问题 | D | 实现层改为写入 stderr 后重跑 |
| DEV-02 | status 命令未定义 --quiet 的具体静默级别 | 方案问题 | P | 规格草稿补充静默级别定义 |

## 完整填写示例

devtool 的 CLI-IMP-2026-003 试跑于 2026-12-10 完成，覆盖 deploy、status、rollback 三个命令。输出与退出码定稿为默认表格与 `--json` 双模式，stdout 仅出数据、stderr 出日志与错误，退出码 0 成功、2 参数错误、3 权限不足、5 依赖不可用。七个真实场景中 RUN-01 至 RUN-07 分别验证了预览、脚本调用、缺参、查询、权限失败、回滚与依赖失败，退出码均符合定稿约定。分离验证通过 RUN-02、RUN-03、RUN-05 三个场景完成，stdout 重定向文件可被 jq 解析，stderr 在成功场景为空。`--json` 解析验证确认四个字段稳定可读。三个 golden 文件已登记并逐字节比对通过。发现两项偏差：DEV-01 中 RUN-06 进度日志误入 stdout，归因为执行问题，下一轮改写入 stderr 后重跑；DEV-02 中 status 的 --quiet 静默级别未定义，归因为方案问题，下一轮在规格草稿补充定义。两项均登记进 C 阶段输入。

## 签署

| 角色 | 姓名 | 日期 | 结论 |
| --- | --- | --- | --- |
| CLI 设计负责人 | 周航 | 2026-12-10 | 试跑完成 |
| 实现工程师 | 郑凯 | 2026-12-10 | 规格已定稿 |
| 测试代表 | 刘洋 | 2026-12-10 | golden 文件确认 |
