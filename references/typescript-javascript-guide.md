# TypeScript / JavaScript 观察指南

## 先看这些文件

- `package.json` (依赖、脚本、入口)
- `tsconfig.json` (TypeScript 配置)
- `vite.config.*`, `webpack.config.*`, `next.config.*`
- `turbo.json`, `nx.json` (monorepo 配置)

## 常见入口

- `src/index.ts`, `src/main.ts`, `server.ts`, `app.ts`
- 框架约定入口：
  - Next.js: `pages/_app.tsx`, `app/layout.tsx`
  - Nest.js: `main.ts` + `@Module` 装饰器
  - Vite/React: `src/main.tsx`
  - Express: `app.js` 或 `server.js`
- npm scripts: `dev`, `build`, `start`, `test`

## 常见边界线索

- `routes/`, `controllers/`, `services/`, `lib/`, `utils/`
- `packages/*` (monorepo 子包)
- 类型定义：`types/`, `*.d.ts`
- API client / schema 定义

## 追流程时重点看

- 路由和中间件链
- 状态管理 (Redux, Zustand, Jotai)
- 构建期别名和路径映射 (`@/`, `~/`)
- 异步调用：Promise, async/await
- 事件和副作用 (useEffect, EventEmitter)

## 框架特定观察点

**Next.js**: App Router vs Pages Router, Server Components, API Routes
**Nest.js**: 依赖注入、模块系统、装饰器
**React**: 组件树、props 流动、context、hooks
**Vue**: 组件、composables、Pinia store
