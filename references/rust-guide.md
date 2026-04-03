# Rust 观察指南

## 先看这些文件

- `Cargo.toml`, `Cargo.lock`
- `src/main.rs` (二进制入口)
- `src/lib.rs` (库入口)
- `examples/`, `benches/`, `tests/`
- `build.rs` (构建脚本)

## 常见入口

- `fn main()` (二进制)
- `pub` 项 (库的公开 API)
- 子命令和 feature flags
- `#[tokio::main]`, `#[actix_web::main]` (异步运行时)

## 常见边界线索

- crate 模块树 (`mod`, `use`)
- trait 与实现 (`impl Trait for Type`)
- error 类型 (`Result<T, E>`, `thiserror`, `anyhow`)
- async runtime 与任务边界 (tokio, async-std)

## 追流程时重点看

- 所有权边界对状态流的影响
- trait 抽象背后的真实实现
- feature flag 改变的行为分支
- `match` 和 `if let` 的模式匹配
- 生命周期标注的约束

## Rust 特有观察点

- 所有权转移 vs 借用 (`&`, `&mut`)
- 智能指针 (`Box`, `Rc`, `Arc`, `RefCell`)
- 错误传播 (`?` 操作符)
- 宏系统 (`macro_rules!`, 过程宏)
- unsafe 代码块的边界
