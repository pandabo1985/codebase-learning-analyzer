# Kotlin 观察指南

## 先看这些文件

- `build.gradle.kts`, `settings.gradle.kts`
- `src/main/kotlin`, `src/main/resources`
- `src/test/kotlin`
- `application.conf` (Ktor)

## 常见入口

- `main` 函数
- Spring Boot: `@SpringBootApplication`
- Ktor: `embeddedServer`, `routing {}`
- Android: `MainActivity`, `Application`
- Multiplatform: `expect`/`actual` 声明

## 常见边界线索

- 包结构 (package)
- `data class` - 数据模型
- `service/`, `repository/` - 分层架构
- 协程与 Flow
- DI 配置 (Koin, Dagger/Hilt)

## 追流程时重点看

- 协程上下文 (`CoroutineScope`, `Dispatchers`)
- suspend 函数调用链
- Flow 数据流
- 配置装配
- 扩展函数是否承载关键业务语义
- sealed class 的状态建模

## Kotlin 特有观察点

- 协程的结构化并发
- Flow 的冷流与热流
- inline/reified 泛型
- 委托属性 (`by lazy`, `by`)
- DSL 构建器
