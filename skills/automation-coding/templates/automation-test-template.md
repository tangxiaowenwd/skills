# 自动化测试模板

> 接口与 UI 各一份骨架。遵循分层（用例 / 业务 / 封装 / 基础）。

## 接口自动化用例

```python
# tests/cases/test_order.py
def test_create_vip_order_with_valid_items(order_api, db):
    # Arrange：数据工厂动态准备，不用固定 ID
    user = data_factory.create_user(level="VIP")
    items = data_factory.create_items(n=2)

    # Act：调用封装好的 client 方法
    resp = order_api.create_order(user=user, items=items)

    # Assert：业务结果 + schema + 副作用
    assert resp.status_code == 200
    assert resp.json()["status"] == "CREATED"
    assert_schema(resp.json(), OrderResponseSchema)
    assert db.query_order(resp.json()["id"]) is not None
```

- 参数化场景用 `@pytest.mark.parametrize`，每组带场景名。
- 错误场景断言错误码 + 语义，不只状态码。

## UI 自动化用例（PO 模式）

```python
# tests/cases/test_checkout.py
def test_vip_user_can_checkout(browser, data_factory):
    # 每用例独立数据
    user = data_factory.create_user(level="VIP")

    # 用例层只调用业务能力，无元素定位
    login_page = LoginPage(browser)
    home_page = login_page.login(user.name, user.password)
    cart_page = home_page.add_first_item_to_cart()
    order_page = cart_page.checkout()

    # 断言业务结果 + 副作用
    assert order_page.success_banner.is_visible()
    assert order_page.order_no.text() != ""
```

- 元素定位与显式等待封装在 PO 类内部。
- 失败自动截图，报告带证据。

## 用例信息

| 项 | 内容 |
| --- | --- |
| 用例编号 / 场景 | |
| 对应用例（test-case） | TC-xx |
| 自动化层级 | 接口 / UI |
| 是否纳入基础集（每次 CI 跑） | 是 / 否 |
| 稳定性 | 稳定 / flaky（需治理） |

## 自检

- [ ] 用例层无底层实现细节（URL / 元素定位）
- [ ] 数据动态生成、可清理，无固定 ID 依赖
- [ ] 无固定 sleep，UI 用显式等待
- [ ] 失败信息含请求 / 响应 / 截图
- [ ] 已接入 CI，报告可视化
