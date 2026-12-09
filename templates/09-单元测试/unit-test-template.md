# 单元测试模板

> 一个被测单元一份。按 AAA 结构组织，命名体现场景。

## 被测单元信息

| 项 | 内容 |
| --- | --- |
| 模块 / 函数 | |
| 对应设计条目 | |
| 对应业务规则 R | |
| 依赖（需注入替身） | |

## 用例清单

| 编号 | 场景 | 类型（正常/边界/异常） | 输入 | 预期输出 / 副作用 | 替身 |
| --- | --- | --- | --- | --- | --- |
| TC-01 | | 正常 | | | |
| TC-02 | | 边界 | | | |
| TC-03 | | 异常 | | | |

## 用例代码骨架

```python
def test_<method>_<scenario>_<expectation>():
    # Arrange
    # 准备被测对象与依赖替身

    # Act
    # 执行一次被测行为

    # Assert
    # 断言可观测输出，失败信息清晰
    pass
```

## 表驱动示例

```python
@pytest.mark.parametrize("input, expected, case_name", [
    (正常值, 预期1, "normal"),
    (边界值, 预期2, "boundary"),
    (非法值, 预期3, "invalid"),
], ids=lambda x: x)
def test_<method>(input, expected, case_name):
    assert <call>(input) == expected
```

## 覆盖情况

| 指标 | 目标 | 实际 |
| --- | --- | --- |
| 行覆盖 | ≥ 80% | |
| 分支覆盖 | ≥ 70% | |
| 关键业务分支 | 100% | |

- [ ] 未覆盖分支已逐一检查，无遗漏逻辑
- [ ] 无"执行但无断言"的假覆盖
