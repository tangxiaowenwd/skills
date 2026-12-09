# AAA 结构 / 命名 / 断言

## AAA 结构

每个测试分三段，中间用空行隔开：

```python
def test_calculate_discount_with_vip_user():
    # Arrange：准备被测对象与依赖
    user = User(level="VIP")
    calculator = DiscountCalculator()

    # Act：执行被测行为
    result = calculator.calculate(user, amount=1000)

    # Assert：断言预期结果
    assert result == 800
```

- **Arrange**：只放与本次断言相关的准备，无关的 setup 移到 fixture。
- **Act**：尽量只有一次调用，被测行为清晰。
- **Assert**：一次断言一个主题，多个相关断言可放一起，但不测无关行为。

## 命名

- 格式推荐：`should_<预期>_when_<条件>` 或 `<方法>_<场景>_<预期>`。
- 好名字让人不读代码就知道测什么：
  - ✅ `should_return_error_when_order_amount_is_negative`
  - ❌ `test_case_1`
- 中文团队可用中文注释补充场景，但方法名保持统一语言。

## 断言

- 断言**可观测输出**（返回值、状态变化、被调用的副作用），不断言内部私有实现。
- 失败信息要明确：好的断言库支持自定义消息，说明"预期什么、实际什么"。
- 避免"断言布尔为真"的弱断言：`assert result` 不如 `assert result.status == "PAID"`。
- 浮点比较用容差，不用 `==`。
- 异常断言要精确到异常类型与关键信息，不只断言"抛异常了"。

## 一个用例一个主题

- 一个用例失败，应该只对应一个原因。
- 如果一个用例里测了三个行为点，失败时要花时间判断是哪个坏了——拆成三个用例。
- 拆分的代价（多几行 setup）远小于定位成本。
