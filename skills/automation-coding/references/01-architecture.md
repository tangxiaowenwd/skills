# 自动化分层 / 框架选型 / 工程结构

## 分层架构

自动化代码和业务代码一样要分层，否则会变成难维护的脚本堆：

```
用例层 (test cases)        —— 业务场景，只描述"做什么"
   ↓
业务层 (tasks/workflows)   —— 组合多个操作形成业务流程
   ↓
封装层 (pages / api clients) —— 页面 / 接口的封装，屏蔽实现细节
   ↓
基础层 (driver / http / util) —— 驱动、请求、工具、配置
```

- 用例层不出现具体的元素定位 / 接口 URL，只调用业务层的能力。
- 封装层变了（页面改版 / 接口路径变），只改封装层，用例不动。

## 框架选型

| 层级 | 选型要点 |
| --- | --- |
| 测试框架 | pytest / JUnit / go test，生态成熟、断言丰富 |
| 接口测试 | requests / RestAssured，配合 schema 校验 |
| UI 测试 | Playwright / Selenium，Playwright 更现代稳定 |
| 数据驱动 | pytest parametrize / TestNG DataProvider / YAML 数据文件 |
| 报告 | Allure / pytest-html，可视化失败原因 |
| 契约测试 | Pact / Schemathesis（按需） |

选型原则：团队熟悉、社区活跃、与语言栈一致，不盲目追新。

## 工程结构示例

```
tests/
├── cases/            # 用例层：按模块 / 场景组织
├── workflows/        # 业务层：可复用的业务流程
├── pages/            # UI 封装：Page Object
├── api/              # 接口封装：client + 请求模型
├── fixtures/         # 数据准备 / 环境初始化
├── data/             # 测试数据（文件 / 工厂）
├── config/           # 环境配置
└── utils/            # 通用工具
```

## 自检

- [ ] 用例 / 业务 / 封装 / 基础四层分离
- [ ] 用例层不出现底层实现细节
- [ ] 框架与团队技术栈一致
- [ ] 目录结构清晰，按职责组织
