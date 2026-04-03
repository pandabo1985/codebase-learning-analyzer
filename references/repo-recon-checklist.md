# 仓库侦察清单

先侦察，再下结论。优先使用快速、低成本的证据。

## 1. 识别仓库类型

优先检查：

- 顶层目录结构
- README 和 `docs/`
- 构建与依赖文件
- Docker / CI / 部署文件
- 测试目录

常用命令：

```bash
ls -la
find . -maxdepth 2 -type f | sort | head -50
```

**常见仓库类型**：
- **应用**：有明确的入口文件和运行时配置
- **库/SDK**：有公开 API 和示例代码
- **服务**：有 Dockerfile、部署配置、健康检查
- **CLI 工具**：有命令注册和参数解析
- **批处理/Pipeline**：有任务定义和调度配置
- **数据/ML**：有数据处理脚本和模型文件
- **单仓多包**：有 workspace 配置和多个子包

## 2. 识别主语言与构建系统

重点文件：

- Python: `pyproject.toml`, `requirements.txt`, `setup.py`, `poetry.lock`
- TS/JS: `package.json`, `pnpm-lock.yaml`, `tsconfig.json`, `yarn.lock`
- Go: `go.mod`, `go.sum`
- Java/Kotlin: `pom.xml`, `build.gradle`, `settings.gradle.kts`
- Rust: `Cargo.toml`, `Cargo.lock`
- C/C++: `CMakeLists.txt`, `Makefile`, `meson.build`, `configure.ac`

**多语言项目**：优先识别主语言（代码量最多、业务逻辑所在）

## 3. 识别运行入口

优先找：

- 可执行入口（`main`, `__main__`, CLI 命令）
- 服务启动器（HTTP server, gRPC server）
- CLI 命令注册（argparse, Click, Cobra）
- 路由注册（Flask, Express, Spring MVC）
- Worker 或 job 启动点（Celery, Sidekiq）

**快速定位技巧**：
```bash
# 查找 main 函数
rg "def main|func main|int main|public static void main"

# 查找服务启动
rg "@app.route|app.listen|http.ListenAndServe|@SpringBootApplication"
```

## 4. 识别关键边界

优先把目录或模块分成：

- **接口层**：API、路由、命令行接口
- **编排层**：业务流程、用例、服务协调
- **领域层**：核心业务逻辑、实体、规则
- **基础设施层**：数据库、缓存、外部 API
- **测试与工具层**：测试、脚本、工具

**常见目录模式**：
- `api/`, `routes/`, `handlers/` → 接口层
- `services/`, `usecases/`, `controllers/` → 编排层
- `domain/`, `models/`, `entities/` → 领域层
- `repository/`, `dao/`, `adapters/` → 基础设施层

## 5. 识别关键状态

优先找：

- **配置加载**：环境变量、配置文件、命令行参数
- **数据模型**：entity, DTO, schema, protobuf
- **数据库访问**：ORM, SQL, migration
- **缓存**：Redis, Memcached, in-memory
- **外部依赖**：API client, 消息队列, 文件系统

**配置文件位置**：
- `.env`, `config/`, `settings/`
- `application.yml`, `application.properties`
- `config.json`, `config.toml`

## 6. 选择一条主流程

优先级建议：

1. **最常见用户路径**（80% 的流量）
2. **最有业务价值的任务**（核心功能）
3. **最容易暴露架构设计的路径**（跨多个模块）

**示例主流程**：
- Web 应用：一次完整的 HTTP 请求处理
- CLI 工具：一个核心命令的执行
- 批处理：一个任务从触发到完成
- 数据管道：一条数据从输入到输出

## 7. 再决定是否用脚本

只有目标仓库主要是 Python 时，再考虑运行本技能附带脚本。

**脚本使用条件**：
1. 仓库主要是 Python
2. 脚本能明显加快侦察速度
3. 已经理解了项目目标和入口

对于非 Python 项目，直接使用手动分析方法。
