# 架构图 / 时序图绘制规范（Mermaid）

## 为什么用 Mermaid

Mermaid 是文本化图表语法，可被模板固定结构、可版本管理、可自动渲染。本 skill 所有图用 Mermaid，禁止粘贴图片或自由描述。

## 架构图

### 系统架构图（flowchart）

用 `flowchart TB/LR` 展示系统组件与依赖。模板固定要求：

```mermaid
flowchart TB
    client[客户端]
    gateway[网关]
    subgraph system[目标系统]
        api[API 层]
        service[服务层]
        repo[数据层]
    end
    db[(数据库)]
    ext[外部服务]
    client --> gateway --> api
    api --> service --> repo --> db
    service --> ext
```

约束：
- 节点命名用代码里的真实模块名 / 服务名。
- 箭头表示真实依赖 / 调用方向。
- 外部依赖用方括号或圆柱体区分。
- 每个图后附一段"代码依据"，列出关键节点的代码位置。

### 模块图

系统较大时，额外画核心模块内部关系图（`flowchart`），展示模块间调用与数据流。

## 时序图

用 `sequenceDiagram` 展示一次功能的完整交互。模板固定要求：

```mermaid
sequenceDiagram
    participant C as 客户端
    participant H as Handler
    participant S as Service
    participant R as Repository
    participant DB as 数据库
    C->>H: 请求 (文件:行号)
    H->>S: 调用 (文件:行号)
    S->>R: 查询 (文件:行号)
    R->>DB: SQL (文件:行号)
    DB-->>R: 结果
    R-->>S: 数据
    S-->>H: 结果
    H-->>C: 响应
```

约束：
- 每个关键消息标注代码位置（文件:行号）。
- 区分同步（`->>`）与返回（`-->>`）。
- 异常分支用 `alt/else` 表示。
- 异步消息用 `-)` 表示。
- 每项核心功能至少一张时序图。

## 图与代码一致性

- 图中的每个节点 / 消息都能在代码里找到对应。
- 箭头方向与实际调用方向一致。
- 不画图里没有代码依据的"理想架构"——只画现状。
- C 阶段图表一致员逐节点核对。

## 常见错误

- 画成"应有的架构"而非"实际的架构" → 只画代码现状。
- 节点用泛化名（"模块 A"）→ 用真实模块名。
- 消息无代码位置 → 每条关键消息标注位置。
- 图与文字描述矛盾 → 以代码为准修正。
