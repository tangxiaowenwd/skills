# 度量工具与配置

## 按语言选工具

| 语言 | 规模 / 复杂度 | 重复检测 | 覆盖率 | 依赖分析 |
| --- | --- | --- | --- | --- |
| Go | gocyclo / gocognit | dupl | go test -cover | go list / goda |
| Python | radon / lizard | pylint (duplicate-code) | coverage.py | pydeps / import-linter |
| TypeScript/JS | eslint (complexity) | jscpd | jest / vitest coverage | madge / dependency-cruiser |
| Java | checkstyle / PMD | CPD (PMD) | JaCoCo | jdeps / Structure101 |
| 通用 | cloc / scc | jscpd / simian | 各语言覆盖工具 | 各语言依赖工具 |

> 工具仅为参考，团队选定后固定在度量计划里，不随意更换；更换需注明并对齐口径。

## 工具配置纪律

1. **固定版本**：记录工具名与版本，避免版本差异导致数据不可比。
2. **固定配置**：阈值、排除目录、最小 token 数等配置固定并存档。
3. **排除项明确**：生成代码、vendor、测试夹具、第三方库通常排除，写明排除规则。
4. **口径对齐**：换工具或换版本时，重新采集基线，确认口径一致。

## 采集注意

- 采集前确认代码处于稳定状态（非半成品提交）。
- 保留原始输出文件，便于复现与审计。
- 覆盖率需在测试跑完后采集，否则数据为 0 或过时。
- 大仓库采集可能较慢，记录采集耗时与时间点。

## 工具不覆盖的指标

部分指标（如认知复杂度、架构分层合理性）工具难以准确度量，需人工评审补充，在报告中标注为"人工评估"并说明评估方法。
