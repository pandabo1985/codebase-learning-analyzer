# Go 观察指南

## 先看这些文件

- `go.mod`, `go.sum`
- `cmd/*` (应用入口)
- `main.go`
- `internal/`, `pkg/`

## 常见入口

- `cmd/<app>/main.go`
- HTTP server 启动 (net/http, gin, echo)
- Cobra/cobra CLI 命令树
- gRPC server 启动

## 常见边界线索

- `cmd/` - 应用入口
- `internal/` - 私有实现（不可被外部导入）
- `pkg/` - 可复用公共包
- 接口定义与实现分离

## 追流程时重点看

- handler → service → repository 链路
- context.Context 传播
- goroutine / channel / worker pool
- 配置加载（viper, env）
- 依赖注入（wire, fx）
- 错误处理（errors.Is, errors.As）

## Go 特有观察点

- defer 语句的资源清理
- select 语句的多路复用
- interface{} 和泛型的使用
- sync.Mutex / sync.RWMutex 的并发控制
