# Python 观察指南

## 先看这些文件

- `pyproject.toml`, `requirements.txt`, `setup.py`
- `manage.py`, `main.py`, `app.py`, `__main__.py`

## 常见入口

- `if __name__ == "__main__"`
- CLI 注册（Click, argparse, Typer）
- WSGI/ASGI 启动（Flask, Django, FastAPI）
- 任务调度（Celery, APScheduler）

## 常见边界线索

- `api/`, `routes/`, `service/`, `repository/`, `models/`
- 包初始化 `__init__.py`
- `settings/`, `config/` 模块

## 追流程时重点看

- 路由或命令分发
- 配置加载（环境变量、配置文件）
- ORM 查询（SQLAlchemy, Django ORM）
- 外部 API 调用（requests, httpx）
- 异常处理和日志

## 框架特定观察点

**Django**: `urls.py` → `views.py` → `models.py` → `serializers.py`
**Flask**: `@app.route` → 视图函数 → 业务逻辑
**FastAPI**: `@app.get/post` → 路径操作函数 → Pydantic 模型

## 可选辅助

本技能附带脚本可用于粗扫模块关系和调用链。
