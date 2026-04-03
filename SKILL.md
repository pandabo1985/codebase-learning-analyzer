---
name: codebase-learning-analyzer
description: 从第一性原理分析陌生代码库，生成结构化学习文档。触发场景：(1) 用户要求"分析代码库"、"理解项目"、"学习这个仓库"；(2) 需要生成架构文档、流程图或学习指南；(3) 新接手项目需要快速上手。输出包括系统目标、架构边界、核心流程和扩展点分析。
---

# Codebase Learning Analyzer

用第一性原理分析代码库。先理解系统，再追踪实现；先找稳定结构，再下钻语言细节。

## 快速示例

假设要分析一个 Python Web 项目：

1. **仓库侦察**：查看 `pyproject.toml`、`requirements.txt`、目录结构
2. **识别入口**：找到 `main.py` 或 `app.py`，确认是 Flask/Django/FastAPI
3. **追踪流程**：从一个 API 端点开始，追踪 请求 → 路由 → 业务逻辑 → 数据库
4. **产出文档**：生成 `PROJECT_SUMMARY.md`、`ARCHITECTURE.md`、`FLOWCHART.md`

对于非 Python 项目，流程相同，只是观察点不同（参考对应语言指南）。

**示例输出**：
- `PROJECT_SUMMARY.md`：项目是一个用户管理 API，核心场景是 CRUD 操作
- `ARCHITECTURE.md`：分为 routes/、services/、models/ 三层
- `FLOWCHART.md`：POST /users 请求的完整处理流程

## 用六个问题建立认知骨架

无论语言或框架如何变化，都先回答这六个问题：

1. **系统目标**：这个仓库解决什么问题，核心用户和核心场景是什么。
2. **运行入口**：程序、服务、任务或构建流程从哪里启动。
3. **模块边界**：主要目录、包、服务、库如何分工，依赖如何流动。
4. **关键状态**：配置、数据模型、持久化、缓存、外部服务如何影响行为。
5. **核心流程**：一次请求、一次命令、一次任务或一次数据处理如何穿过系统。
6. **扩展与调试点**：怎样加功能、改行为、写测试、做观测和定位故障。

把这六个问题作为主线。语言 guide 只负责告诉你“去哪里找证据”。

## 按顺序执行分析

### 1. 先做仓库侦察

- 浏览目录结构、README、构建文件、依赖文件、测试目录、配置文件
- 判断仓库类型：应用、库、服务、CLI、批处理、数据/ML、单仓多包
- 识别主语言和次语言

优先读取 `references/repo-recon-checklist.md`。
需要快速查找时，读取 `references/quick-reference.md`。

### 2. 再套用第一性原理框架

围绕六个问题记录证据，不要从某个函数或某种 AST 能力出发倒推理解。

需要完整框架时，读取 `references/first-principles-framework.md`。

### 3. 再按语言选择观察点

只读取与目标仓库匹配的语言 guide：

- Python: `references/python-guide.md`
- TypeScript / JavaScript: `references/typescript-javascript-guide.md`
- Go: `references/go-guide.md`
- Java: `references/java-guide.md`
- Rust: `references/rust-guide.md`
- C / C++: `references/cpp-guide.md`
- Kotlin: `references/kotlin-guide.md`

多语言仓库只加载相关 guide，不要一次性读全。

### 4. 再追核心流程

优先追一条最重要的主路径，例如：

- 一次 Web 请求
- 一次 CLI 命令
- 一次任务调度
- 一次消息消费
- 一次训练或推理流程

追踪时始终记录：

- 入口
- 关键条件分支
- 状态变化
- 外部依赖调用
- 输出或副作用

需要模式提示时，读取 `references/analysis-patterns.md`。

### 5. 最后产出学习文档

默认产出：

- `PROJECT_SUMMARY.md`
- `ARCHITECTURE.md`
- `FLOWCHART.md`
- `LEARNING_QA.md`

模板见 `references/output-templates.md`。

## 只在合适时使用脚本

`scripts/` 下的脚本是 **Python 项目辅助工具**，不是通用技能的前提：

- `analyze_architecture.py`: 粗略扫描 Python 模块、类、函数和导入关系
- `trace_execution.py`: 粗略追踪 Python 函数调用链
- `generate_learning_docs.py`: 为 Python 项目生成学习文档骨架

只在以下条件同时成立时使用它们：

1. 目标仓库主要是 Python
2. 脚本能明显加快侦察
3. 你已经先理解了项目目标和入口

如果目标仓库不是 Python，直接按本技能的方法层工作流分析，不要强行套脚本。

## 保持输出可学习

- 用代码证据支撑结论，引用格式优先使用 `path/to/file:line`
- 先写”为什么这样设计”，再写”代码在哪里”
- 只画关键路径，不画全量噪音图
- 遇到大仓库时，先缩小到核心模块或一个主流程
- 把未知项显式写成”待验证假设”，不要假装已经确认

**避免常见偏差**：不要把”能被脚本扫到的东西”误当成”最重要的东西”；不要在没找到入口和关键状态前就深挖局部实现；不要默认 README 可信，用代码和配置交叉验证。

需要更多分析技巧和质量标准时，读取 `references/best-practices.md`。
遇到分析困难或输出问题时，读取 `references/common-mistakes.md`。

## 在这些情况下加深分析

- **需要解释复杂架构时**：补充模块边界、依赖方向、关键状态
- **需要解释核心算法时**：补充输入输出、状态转移、复杂度与关键代码
- **需要帮助新同学上手时**：补充运行方式、调试入口、测试路径、扩展点
- **需要解释多服务或单仓多包结构时**：先拆边界，再分别追主流程

## 常见问题处理

**Q: 代码库太大，无从下手？**
A: 先缩小范围到一个核心模块或主流程，不要试图一次理解全部。

**Q: 文档和代码不一致？**
A: 以代码为准，用配置和测试交叉验证。

**Q: 找不到明确的入口？**
A: 查看 CI/CD 配置、Docker 启动命令、package.json scripts。

**Q: 模块职责不清晰？**
A: 画依赖图，看哪些模块被依赖最多，哪些模块依赖最多。

**Q: 不确定某个功能是否重要？**
A: 查看测试覆盖率、git 提交历史、issue 讨论。
