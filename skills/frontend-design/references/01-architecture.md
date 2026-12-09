# 前端架构 / 技术栈 / 目录 / 工程化

## 技术栈选型

| 领域 | 常见选型 | 选型依据 |
| --- | --- | --- |
| 框架 | Vue 3 / React / Angular | 团队熟悉度、生态、项目规模 |
| 语言 | TypeScript | B 端中大型项目强烈建议，类型即契约 |
| 状态管理 | Pinia / Zustand / Redux | 与框架配套，服务端状态另用专门方案 |
| 路由 | Vue Router / React Router | 与框架配套 |
| 组件库 | Element Plus / Ant Design / 自研 | 与设计系统一致，可定制 |
| 请求层 | Axios / fetch 封装 + TanStack Query | 统一拦截、缓存、重试 |
| 构建 | Vite / Webpack | 新项目优先 Vite |
| 测试 | Vitest / Jest + Testing Library / Playwright | 单元 / 组件 / E2E |

## 分层结构

```
views/pages   → 页面：编排组件、连接路由、负责数据获取
components    → 组件：可复用 UI，按业务域 / 通用分层
composables   → 组合式逻辑：可复用的状态与副作用逻辑
stores        → 客户端状态：跨页面共享的 UI 状态
api/services  → 接口层：请求封装、类型定义、数据转换
router        → 路由：页面映射、守卫、权限
utils         → 纯工具函数
types         → 类型定义：与后端契约对齐
```

依赖方向单向：页面 → 组件 → 工具 / api，组件不反向依赖页面。

## 目录组织原则

- **按业务域组织优先**，再按类型分层——一个业务域的页面 / 组件 / api 就近放置，避免跨目录跳转。
- 通用组件（跨业务域复用）单独放 `components/common` 或 `ui`。
- 类型定义与接口契约同源（可由 OpenAPI 生成）。

## 工程化

- TypeScript 严格模式，禁用 `any`（确需时用 `unknown` + 收窄）。
- ESLint + Prettier 统一风格，CI 强制检查。
- 路径别名、环境变量分环境配置。
- 构建产物可复现，依赖锁定。

## 自检

- [ ] 技术栈与团队 / 项目匹配，理由清晰
- [ ] 分层单向依赖，无循环
- [ ] 按业务域组织，通用组件独立
- [ ] TS 严格模式，风格统一
