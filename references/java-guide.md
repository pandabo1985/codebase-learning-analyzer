# Java 观察指南

## 先看这些文件

- `pom.xml` (Maven)
- `build.gradle`, `settings.gradle` (Gradle)
- `src/main/java`, `src/main/resources`
- `src/test/java`
- `application.properties`, `application.yml`

## 常见入口

- `main` 方法
- Spring Boot: `@SpringBootApplication`
- Job/Scheduler: `@Scheduled`, Quartz
- Servlet: `web.xml`, `@WebServlet`

## 常见边界线索

- `controller/` - 接口层
- `service/` - 业务逻辑层
- `repository/`, `dao/` - 数据访问层
- `config/` - 配置类
- `dto/`, `entity/`, `vo/` - 数据对象
- `mapper/` - 对象映射

## 追流程时重点看

- 请求或命令进入点
- Bean 装配和依赖注入 (`@Autowired`, `@Component`)
- 事务边界 (`@Transactional`)
- 异常处理链 (`@ExceptionHandler`, `@ControllerAdvice`)
- AOP 切面 (`@Aspect`, `@Around`)

## 框架特定观察点

**Spring Boot**: 自动配置、starter 依赖、profiles
**Spring MVC**: `@RequestMapping`, `@RestController`
**MyBatis**: XML mapper, `@Mapper` 接口
**JPA/Hibernate**: `@Entity`, `@Repository`, JPQL
