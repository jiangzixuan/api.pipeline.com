# 仓库指南

## 项目结构与模块组织

本仓库是一个小型 FastAPI 服务。`Main.py` 创建应用、配置中间件与全局异常处理，并注册 API 路由。HTTP 路径及请求模型放在 `routers/`；响应编排放在 `controllers/`；数据库与领域逻辑放在 `services/`；Pydantic 数据模型放在 `models/`；通用集成和辅助函数放在 `utils/`。`Filter.py` 负责令牌鉴权及请求签名。

`Test.py` 目前仅为占位文件。新增自动化测试应放入 `tests/`，并与源码结构对应，例如 `tests/routers/test_user.py`。不要提交 `__pycache__/`、日志、上传文件或编辑器元数据。

## 构建、测试与开发命令

仓库尚未提供依赖清单。开发前请使用虚拟环境并安装源码中引用的依赖：

```bash
python -m venv .venv
source .venv/bin/activate
pip install fastapi uvicorn pydantic pymysql requests openai python-multipart pytest
```

- `uvicorn Main:app --reload`：在 `http://127.0.0.1:8000` 启动热重载服务，接口文档位于 `/docs`。
- `python Main.py`：在 8000 端口直接启动服务。
- `python -m compileall Main.py Filter.py routers controllers services models utils`：执行快速语法检查。
- `python -m pytest`：运行测试套件（添加测试后使用）。

修改路由文件时，应同步维护 `Main.py` 中的导入和注册；无效导入会导致应用无法启动。

## 编码风格与命名约定

使用 Python 3、UTF-8、四空格缩进及 PEP 8 间距。函数、变量、接口路径和新模块优先使用 `snake_case`，Pydantic 模型与类使用 `PascalCase`。公共函数应添加类型注解，路由层应保持轻量。现有 `PascalCase` 函数属于历史接口，修改时需保持兼容；新接口采用上述约定。仓库未配置格式化或检查工具，请手动整理导入并删除未使用项。

## 测试规范

使用 `pytest`，测试文件命名为 `test_*.py`，测试函数命名为 `test_<行为>`。覆盖成功、参数校验、鉴权和数据库失败路径。MySQL、微信及 LLM/HTTP 调用必须使用 mock，单元测试不得访问生产服务。当前没有强制覆盖率门槛，但行为变更应附带回归测试。

## 安全与配置

禁止提交 API 密钥、数据库密码、签名密钥、令牌或用户数据。配置应从环境变量读取，并在 `.env.example` 中提供无敏感信息的占位值；确保 `.env` 被忽略。上传功能需校验扩展名，测试文件不得写入生产目录。

## 提交与拉取请求规范

当前检出目录不含可用的 Git 历史，无法归纳既有提交风格。请使用简短、祈使式提交信息，例如 `fix: 校验上传文件名`，并保持单次提交目标明确。拉取请求应说明行为变化、列出验证命令、关联相关问题；API 变更需附示例请求与响应，并明确标注数据结构、配置或迁移要求。
