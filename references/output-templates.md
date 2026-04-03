# 输出模板

所有文档都优先回答”为什么”和”如何”，并附代码证据。

## PROJECT_SUMMARY.md

```markdown
# 项目名称

## 项目目标
- **解决的问题**：用一句话说清楚这个项目是做什么的
- **主要使用者**：内部团队 / 外部用户 / 其他系统
- **核心场景**：列出 2-3 个最重要的使用场景

## 仓库画像
- **主语言/技术栈**：Python 3.11 + FastAPI + PostgreSQL
- **仓库类型**：应用 | 库 | 服务 | CLI | 单仓多包 | 其他
- **主要入口**：`src/main.py:15` - FastAPI 应用启动

## 核心模块

### 模块名（如：用户管理模块）
- **职责**：负责用户的 CRUD 操作和权限验证
- **关键文件**：
  - `src/users/service.py:23` - 用户业务逻辑
  - `src/users/repository.py:45` - 数据库访问
- **与其他模块的关系**：被认证模块调用，依赖数据库模块

### 另一个模块
...

## 技术亮点
- 使用了什么特殊的技术或模式
- 有哪些值得学习的设计

## 学习建议
1. **先读**：`README.md`、`src/main.py`、核心配置文件
2. **再追**：选择一个 API 端点，追踪完整流程
3. **最后看**：测试用例、工具脚本、部署配置
```

## ARCHITECTURE.md

```markdown
# 架构分析

## 架构摘要
- **边界划分**：采用三层架构（Controller - Service - Repository）
- **依赖方向**：高层依赖低层，业务层不依赖基础设施细节
- **关键状态**：配置来自环境变量，数据存储在 PostgreSQL

## 模块分解

### 接口层（API Layer）
- **职责**：处理 HTTP 请求，参数验证，响应格式化
- **输入**：HTTP Request
- **输出**：HTTP Response (JSON)
- **依赖**：Service 层
- **关键文件**：
  - `src/api/routes/users.py:10` - 用户相关路由
  - `src/api/middleware/auth.py:5` - 认证中间件

### 业务层（Service Layer）
- **职责**：业务逻辑编排，事务管理
- **输入**：DTO 对象
- **输出**：业务结果或异常
- **依赖**：Repository 层
- **关键文件**：`src/services/user_service.py:20`

### 数据层（Repository Layer）
- **职责**：数据库访问，ORM 操作
- **输入**：查询条件
- **输出**：Entity 对象
- **依赖**：数据库
- **关键文件**：`src/repositories/user_repo.py:15`

## 关键状态与配置

### 配置来源
1. **环境变量**：`DATABASE_URL`, `SECRET_KEY`
2. **配置文件**：`config/settings.py` - 默认配置
3. **优先级**：环境变量 > 配置文件 > 默认值

### 数据模型
- **User**：用户实体（`src/models/user.py:10`）
- **Session**：会话管理（`src/models/session.py:8`）

### 外部依赖
- **PostgreSQL**：主数据库
- **Redis**：缓存和会话存储
- **外部 API**：第三方认证服务

## 架构图

```mermaid
graph TD
    A[HTTP Request] --> B[API Layer]
    B --> C[Service Layer]
    C --> D[Repository Layer]
    D --> E[Database]
    C --> F[External API]
    B --> G[Redis Cache]
```

## 设计模式
- **依赖注入**：使用 FastAPI 的依赖注入系统
- **Repository 模式**：数据访问抽象
- **DTO 模式**：数据传输对象
```

## FLOWCHART.md

```markdown
# 核心流程

## 目标流程：用户注册

- **触发条件**：POST /api/users/register
- **起点**：API 路由接收请求
- **终点**：返回用户信息和 token

## 流程图

```mermaid
sequenceDiagram
    participant Client
    participant API
    participant Service
    participant Repository
    participant DB
    
    Client->>API: POST /register
    API->>API: 参数验证
    API->>Service: create_user(dto)
    Service->>Service: 密码加密
    Service->>Repository: save(user)
    Repository->>DB: INSERT
    DB-->>Repository: user_id
    Repository-->>Service: User
    Service->>Service: 生成 token
    Service-->>API: UserResponse
    API-->>Client: 201 Created
```

## 关键节点说明

### 1. 参数验证（`src/api/routes/users.py:25`）
- **为什么重要**：防止无效数据进入系统
- **做了什么**：使用 Pydantic 验证邮箱格式、密码强度

### 2. 密码加密（`src/services/user_service.py:45`）
- **为什么重要**：安全存储用户密码
- **做了什么**：使用 bcrypt 加密，加盐处理

### 3. 事务管理（`src/services/user_service.py:50`）
- **为什么重要**：保证数据一致性
- **做了什么**：使用数据库事务，失败时回滚

### 4. Token 生成（`src/services/auth_service.py:30`）
- **为什么重要**：用户身份认证
- **做了什么**：生成 JWT token，设置过期时间

## 异常处理

- **邮箱已存在**：返回 409 Conflict
- **数据库错误**：返回 500 Internal Server Error
- **验证失败**：返回 422 Unprocessable Entity
```

## LEARNING_QA.md

```markdown
# 学习问答

## 基础问题

### Q: 这个项目最重要的入口是什么？
A: `src/main.py:15` - FastAPI 应用启动入口。这里初始化了应用、注册路由、配置中间件。

### Q: 真正的业务核心在哪一层？
A: Service 层（`src/services/`）。这里包含了所有业务逻辑，如用户注册、权限验证、数据处理等。

### Q: 配置或状态从哪里影响行为？
A: 
- 环境变量：`DATABASE_URL` 决定数据库连接
- Feature flags：`config/features.py` 控制功能开关
- 缓存：Redis 存储会话和临时数据

## 运行问题

### Q: 如何运行这个项目？
A:
```bash
# 1. 安装依赖
pip install -r requirements.txt

# 2. 设置环境变量
export DATABASE_URL=”postgresql://...”
export SECRET_KEY=”...”

# 3. 运行数据库迁移
alembic upgrade head

# 4. 启动服务
uvicorn src.main:app --reload
```

### Q: 如何运行测试？
A:
```bash
# 单元测试
pytest tests/unit/

# 集成测试
pytest tests/integration/

# 覆盖率报告
pytest --cov=src tests/
```

## 扩展问题

### Q: 新功能通常从哪里接入？
A:
1. 在 `src/api/routes/` 添加新路由
2. 在 `src/services/` 添加业务逻辑
3. 在 `src/repositories/` 添加数据访问（如需要）
4. 在 `tests/` 添加测试用例

### Q: 如何添加新的 API 端点？
A: 参考 `src/api/routes/users.py` 的模式：
```python
@router.post(“/endpoint”)
async def handler(dto: RequestDTO, service: Service = Depends()):
    result = await service.process(dto)
    return ResponseDTO.from_entity(result)
```

## 调试问题

### Q: 调试时优先看哪里？
A:
1. **日志**：`logs/app.log` - 应用日志
2. **数据库查询**：开启 SQL 日志查看慢查询
3. **API 响应**：使用 `/docs` 查看 Swagger 文档
4. **断点调试**：在 Service 层设置断点

### Q: 常见错误有哪些？
A:
- **数据库连接失败**：检查 `DATABASE_URL` 环境变量
- **认证失败**：检查 token 是否过期
- **导入错误**：确保虚拟环境已激活

## 架构问题

### Q: 为什么采用三层架构？
A: 
- **关注点分离**：API、业务、数据各司其职
- **易于测试**：每层可以独立测试
- **易于维护**：修改一层不影响其他层

### Q: 依赖注入是如何工作的？
A: 使用 FastAPI 的 `Depends()`，在路由函数中声明依赖，框架自动注入实例。参考 `src/api/dependencies.py`。
```

## 引用规范

- **文件引用**：优先使用 `path/to/file:line` 格式
- **最小化引用**：只引用支撑结论所需的最小代码位置
- **职责优先**：图中节点名称使用”职责”而不是原始文件名堆砌
- **代码示例**：关键逻辑提供简短代码片段

## 文档质量检查清单

写完文档后，检查：
- [ ] 每个结论都有代码证据支撑
- [ ] 文件引用格式正确（`path:line`）
- [ ] 流程图清晰，节点不超过 10 个
- [ ] 回答了”为什么”而不只是”是什么”
- [ ] 提供了可执行的命令示例
- [ ] 没有过时或错误的信息
