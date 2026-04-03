# 常见分析模式

按仓库形态选择重点，不要用一套套路硬套所有代码库。

## Web 服务

重点：

- **请求入口**：路由定义、中间件链
- **路由到处理器的映射**：URL → Controller/Handler
- **中间件/过滤器**：认证、授权、日志、限流
- **业务编排**：Service 层的业务逻辑组合
- **数据访问和外部调用**：Repository、API Client

**追踪路径**：
```
HTTP Request → Middleware → Router → Controller → Service → Repository → Database
                                                          ↓
                                                    External API
```

**关键观察点**：
- 请求/响应的数据转换（DTO ↔ Entity）
- 错误处理和异常传播
- 事务边界
- 缓存策略

## CLI / 工具型仓库

重点：

- **命令注册**：命令树、子命令结构
- **参数解析**：flags, options, arguments
- **子命令分发**：命令路由到处理函数
- **执行上下文与配置加载**：全局配置、命令特定配置

**追踪路径**：
```
CLI Input → Parser → Command Router → Command Handler → Business Logic → Output
```

**关键观察点**：
- 配置优先级（默认值 < 配置文件 < 环境变量 < 命令行参数）
- 输出格式化（JSON, YAML, Table）
- 错误处理和退出码

## 库 / SDK

重点：

- **公开 API**：导出的函数、类、接口
- **核心抽象**：主要的 trait/interface/protocol
- **内部扩展点**：插件系统、钩子、回调
- **测试如何体现正确用法**：示例和集成测试

**追踪路径**：
```
Public API → Internal Implementation → Core Logic → Extension Points
```

**关键观察点**：
- API 设计模式（Builder, Factory, Strategy）
- 向后兼容性保证
- 错误处理约定

## Worker / Batch / Pipeline

重点：

- **任务触发源**：定时、消息队列、事件
- **作业分阶段处理**：Extract → Transform → Load
- **状态持久化**：任务状态、检查点、结果
- **重试、幂等、失败恢复**：错误处理策略

**追踪路径**：
```
Trigger → Task Queue → Worker → Process → Checkpoint → Result Storage
                                    ↓
                              Retry Logic
```

**关键观察点**：
- 并发控制（worker pool, rate limiting）
- 任务优先级和调度
- 监控和告警

## 单仓多包 / Monorepo

重点：

- **package 或 module 边界**：依赖关系图
- **共享代码与应用代码的关系**：公共库 vs 业务应用
- **构建与发布图**：构建顺序、依赖传递
- **哪些包是真正核心路径**：区分基础设施和业务核心

**追踪路径**：
```
Root Workspace → Shared Packages → Application Packages → Build Artifacts
```

**关键观察点**：
- 包之间的依赖方向（避免循环依赖）
- 版本管理策略
- 构建缓存和增量构建

## 数据 / ML 仓库

重点：

- **数据输入与预处理**：数据加载、清洗、特征工程
- **训练/推理入口**：训练脚本、推理服务
- **模型与配置**：模型架构、超参数、检查点
- **指标、评估、产物输出**：评估指标、模型导出

**追踪路径**：
```
Raw Data → Preprocessing → Feature Engineering → Model Training → Evaluation → Deployment
                                                        ↓
                                                  Checkpoints
```

**关键观察点**：
- 数据版本管理
- 实验跟踪（MLflow, Weights & Biases）
- 模型版本和部署策略

## 遇到复杂系统时这样降维

1. **先选一个业务路径**：最核心的用户场景
2. **再选一组关键状态**：影响该路径的配置和数据
3. **最后补边缘路径和异常路径**：错误处理、降级策略

**降维技巧**：
- 忽略不影响主流程的辅助功能
- 暂时跳过复杂的优化逻辑
- 先理解 happy path，再补充 error path
