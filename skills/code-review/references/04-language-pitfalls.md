# 常见语言陷阱

按评审中高频问题整理，评审对应语言时重点扫。仅列陷阱，不替代完整语言规范。

## Go

- **错误吞掉**：`err` 被 `_` 丢弃，或只 `return err` 无上下文 → 用 `fmt.Errorf("...: %w", err)` 带上下文。
- **goroutine 泄漏**：启动的 goroutine 无退出条件、无 context 绑定 → 检查 select + ctx.Done()。
- **context 未传递**：跨服务 / DB 调用用 `context.Background()` 而非传入的 ctx → 取消无法传播。
- **循环变量捕获**：闭包捕获循环变量（Go 1.22 前）值错误。
- **nil map 写入**：未初始化的 map 直接赋值 panic。
- **slice 共享底层数组**：截取后 append 污染原数组。
- **锁拷贝**：结构体含 mutex 被值拷贝 → 用指针。

## Python

- **可变默认参数**：`def f(x=[])` 默认值跨调用共享 → 用 `None` + 内部初始化。
- **异常裸捕获**：`except:` 吞掉所有异常（含 KeyboardInterrupt）→ 指定异常类型。
- **浅拷贝陷阱**：嵌套结构浅拷贝导致意外共享。
- **生成器一次性**：生成器被多次消费得到空结果。
- **循环导入**：模块相互 import 导致 ImportError → 代码层分离（不用 TYPE_CHECKING / lazy import 掩盖）。
- **GIL 与 IO**：CPU 密集用多进程、IO 密集用线程 / asyncio，用错模型性能差。

## TypeScript / JavaScript

- **any 泛滥**：滥用 `any` 绕过类型检查 → 用 unknown + 收窄。
- **异步未 await**：Promise 未 await 导致顺序错误、错误未捕获。
- **空值判断**：`==` 与 `===`、`?.` 与 `??` 混用导致隐形类型转换。
- **闭包捕获**：循环中 var 捕获最终值 → 用 let。
- **状态可变**：直接修改 state（Vue / React）导致视图不更新或难以追踪。
- **依赖数组遗漏**：useEffect 依赖不全导致闭包陈旧值。

## 通用（跨语言）

- **硬编码配置**：环境相关值写死在代码里 → 外置到配置。
- **时间戳自算**：手算 Unix 时间戳易错年份 → 用系统 API 获取。
- **边界条件**：空集合、单元素、最大值、并发首请求（冷启动）。
