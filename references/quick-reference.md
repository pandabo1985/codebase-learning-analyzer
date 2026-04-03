# 快速参考卡片

## 六问题速查

1. **系统目标** - 解决什么问题？核心用户是谁？
2. **运行入口** - 从哪里启动？如何装配依赖？
3. **模块边界** - 如何分工？依赖如何流动？
4. **关键状态** - 配置从哪来？哪些状态影响行为？
5. **核心流程** - 请求/任务如何穿过系统？
6. **扩展调试** - 如何加功能？如何定位故障？

## 语言快速定位

| 语言 | 依赖文件 | 入口模式 | 关键目录 |
|------|---------|---------|---------|
| Python | `pyproject.toml`, `requirements.txt` | `if __name__ == "__main__"` | `src/`, `app/` |
| Go | `go.mod` | `func main()` | `cmd/`, `internal/`, `pkg/` |
| TypeScript/JS | `package.json` | `src/main.ts`, `index.ts` | `src/`, `lib/` |
| Java | `pom.xml`, `build.gradle` | `public static void main` | `src/main/java/` |
| Kotlin | `build.gradle.kts` | `fun main()` | `src/main/kotlin/` |
| Rust | `Cargo.toml` | `fn main()` | `src/` |
| C/C++ | `CMakeLists.txt`, `Makefile` | `int main()` | `src/`, `include/` |

## 常见仓库类型识别

| 类型 | 特征 | 关键文件 |
|------|------|---------|
| Web 服务 | 路由、中间件、API | `routes/`, `controllers/`, `Dockerfile` |
| CLI 工具 | 命令注册、参数解析 | `cmd/`, `cli/`, 可执行文件 |
| 库/SDK | 公开 API、示例 | `lib/`, `examples/`, `docs/` |
| 批处理 | 任务定义、调度 | `jobs/`, `tasks/`, `workers/` |
| 单仓多包 | workspace 配置 | `packages/`, `lerna.json`, `pnpm-workspace.yaml` |
| 数据/ML | 数据处理、模型 | `data/`, `models/`, `notebooks/` |

## 快速命令

```bash
# 查看目录结构
ls -la
find . -maxdepth 2 -type f | sort | head -50

# 查找入口
rg "def main|func main|int main|public static void main"

# 查找路由
rg "@app.route|@router|app.listen|http.ListenAndServe"

# 查找配置
rg "config|settings|env" --type-add 'config:*.{json,yaml,yml,toml,ini,env}' -t config

# 查看最近修改
git log --oneline --graph --all -20
```

## 分析时间估算

| 深度 | 时间 | 产出 |
|------|------|------|
| 快速 | 1-2h | PROJECT_SUMMARY.md |
| 中等 | 半天 | + ARCHITECTURE.md |
| 深入 | 1 天 | + FLOWCHART.md + LEARNING_QA.md |
| 全面 | 3-5 天 | 完整文档 + 改进建议 |

## 常见错误速查

| 错误 | 症状 | 解决方案 |
|------|------|---------|
| 过早深入 | 研究细节但不知道作用 | 先回答六问题 |
| 工具误导 | 认为被依赖多=重要 | 区分技术依赖和业务重要性 |
| 忽略状态 | 只追函数调用 | 同时追踪数据流和配置 |
| 文档成索引 | 只列类和方法 | 解释"为什么"而非"是什么" |
| 信任 README | 文档与代码不符 | 以代码为准，交叉验证 |

## 输出文档检查清单

**PROJECT_SUMMARY.md**:
- [ ] 一句话说清楚项目是做什么的
- [ ] 列出 3-5 个核心模块
- [ ] 提供学习路径

**ARCHITECTURE.md**:
- [ ] 画出模块依赖图
- [ ] 标注配置来源
- [ ] 用 `path:line` 引用代码

**FLOWCHART.md**:
- [ ] 流程图不超过 10 个节点
- [ ] 标注状态变化
- [ ] 解释关键节点

**LEARNING_QA.md**:
- [ ] 回答如何运行、测试、调试
- [ ] 提供具体命令示例
- [ ] 指出扩展点

## 紧急救援

**找不到入口？**
→ 查看 CI/CD、Docker、package.json scripts

**代码太乱？**
→ 先找最近修改的文件（`git log --stat`）

**文档过时？**
→ 以代码为准，用测试用例验证

**看不懂架构？**
→ 追踪一个最简单的请求/命令

**时间不够？**
→ 只分析核心模块，其他标记为"待分析"
