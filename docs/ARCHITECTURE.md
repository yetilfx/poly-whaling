# ARCHITECTURE - 系统架构文档

## 文档信息

| 项目名称 | Poly Whaling |
|---------|-------------|
| 版本 | v0.1.0 |
| 创建日期 | 2026-02-03 |
| 最后更新 | 2026-02-03 |

---

## 1. 系统概述

### 1.1 项目简介
Poly Whaling 是一个前后端分离的 Web 应用项目。

### 1.2 技术栈

| 层级 | 技术选型 |
|-----|---------|
| 前端框架 | React 18 + TypeScript |
| 前端构建 | Vite |
| 前端样式 | Tailwind CSS |
| 包管理器(前端) | Yarn |
| 后端框架 | FastAPI (Python 3.12+) |
| 包管理器(后端) | UV |
| 数据库 | SQLite (WAL 并行模式) |
| API 规范 | RESTful |

---

## 2. 系统架构图

```
┌─────────────────────────────────────────────────────────────────┐
│                         客户端 (Browser)                         │
└─────────────────────────────────────────────────────────────────┘
                                  │
                                  ▼
┌─────────────────────────────────────────────────────────────────┐
│                     前端 (React + Vite)                          │
│                     http://localhost:5173                        │
│  ┌───────────┐  ┌───────────┐  ┌───────────┐  ┌───────────┐    │
│  │   Pages   │  │Components │  │  Hooks    │  │  Utils    │    │
│  └───────────┘  └───────────┘  └───────────┘  └───────────┘    │
└─────────────────────────────────────────────────────────────────┘
                                  │
                                  │ HTTP/REST API
                                  ▼
┌─────────────────────────────────────────────────────────────────┐
│                    后端 (FastAPI + Uvicorn)                      │
│                     http://localhost:8000                        │
│  ┌───────────┐  ┌───────────┐  ┌───────────┐  ┌───────────┐    │
│  │   Routes  │  │  Services │  │  Models   │  │  Schemas  │    │
│  └───────────┘  └───────────┘  └───────────┘  └───────────┘    │
└─────────────────────────────────────────────────────────────────┘
                                  │
                                  ▼
┌─────────────────────────────────────────────────────────────────┐
│                      数据库 (SQLite WAL Mode)                    │
└─────────────────────────────────────────────────────────────────┘
```

---

## 3. 目录结构

```
poly-whaling/
├── .gitignore                          # Git 忽略文件配置
│
├── docs/                               # 项目文档
│   ├── ARCHITECTURE.md                 # 系统架构文档
│   ├── PRD.md                          # 产品需求文档
│   ├── TASK.md                         # 任务文档
│   └── TEST_CASES.md                   # 测试用例文档
│
├── backend/                            # 后端项目 (Python/UV/FastAPI)
│   ├── .env.example                    # 环境变量示例
│   ├── .gitignore                      # 后端 Git 忽略配置
│   ├── .python-version                 # Python 版本锁定
│   ├── README.md                       # 后端说明文档
│   ├── pyproject.toml                  # Python 项目配置 (UV)
│   ├── uv.lock                         # UV 依赖锁定文件
│   ├── main.py                         # 开发入口 (可选)
│   │
│   ├── app/                            # 应用主目录
│   │   ├── __init__.py
│   │   ├── main.py                     # FastAPI 应用入口
│   │   │
│   │   ├── api/                        # API 层
│   │   │   ├── __init__.py
│   │   │   └── routes/                 # 路由定义
│   │   │       ├── __init__.py
│   │   │       └── health.py           # 健康检查路由
│   │   │
│   │   ├── core/                       # 核心配置
│   │   │   ├── __init__.py
│   │   │   └── config.py               # 应用配置 (Settings)
│   │   │
│   │   ├── models/                     # 数据库模型 (ORM)
│   │   │   └── __init__.py
│   │   │
│   │   ├── schemas/                    # Pydantic 数据模型
│   │   │   └── __init__.py
│   │   │
│   │   ├── services/                   # 业务逻辑层
│   │   │   └── __init__.py
│   │   │
│   │   └── utils/                      # 工具函数
│   │       └── __init__.py
│   │
│   └── tests/                          # 后端测试
│       └── __init__.py
│
└── frontend/                           # 前端项目 (React/Yarn/Tailwind)
    ├── .env.example                    # 环境变量示例
    ├── .gitignore                      # 前端 Git 忽略配置
    ├── README.md                       # 前端说明文档
    ├── index.html                      # HTML 入口
    ├── package.json                    # Node.js 项目配置
    ├── yarn.lock                       # Yarn 依赖锁定文件
    │
    ├── eslint.config.js                # ESLint 配置
    ├── postcss.config.js               # PostCSS 配置
    ├── tailwind.config.js              # Tailwind CSS 配置
    ├── tsconfig.json                   # TypeScript 配置
    ├── tsconfig.app.json               # 应用 TS 配置
    ├── tsconfig.node.json              # Node TS 配置
    ├── vite.config.ts                  # Vite 构建配置
    │
    ├── public/                         # 公共静态资源
    │   └── vite.svg                    # Vite 图标
    │
    └── src/                            # 源代码目录
        ├── App.tsx                     # 根组件
        ├── main.tsx                    # 应用入口
        ├── index.css                   # 全局样式 (Tailwind)
        ├── vite-env.d.ts               # Vite 类型声明
        │
        ├── assets/                     # 静态资源
        │   └── react.svg               # React 图标
        │
        ├── components/                 # 可复用组件 (待创建)
        ├── pages/                      # 页面组件 (待创建)
        ├── hooks/                      # 自定义 Hooks (待创建)
        ├── services/                   # API 调用服务 (待创建)
        └── utils/                      # 工具函数 (待创建)
```

---

## 4. 后端架构

### 4.1 分层架构

```
┌─────────────────────────────────────┐
│           Routes (路由层)            │  ← 处理 HTTP 请求/响应
├─────────────────────────────────────┤
│          Schemas (数据校验)          │  ← 请求/响应数据验证
├─────────────────────────────────────┤
│          Services (业务层)           │  ← 业务逻辑处理
├─────────────────────────────────────┤
│          Models (数据层)             │  ← 数据库操作
└─────────────────────────────────────┘
```

### 4.2 核心模块说明

| 模块 | 路径 | 职责 |
|-----|------|------|
| Routes | `app/api/routes/` | 定义 API 端点，处理请求路由 |
| Schemas | `app/schemas/` | 定义请求/响应的数据结构 |
| Services | `app/services/` | 实现业务逻辑 |
| Models | `app/models/` | 定义数据库表结构 |
| Core | `app/core/` | 配置、安全、依赖注入 |
| Utils | `app/utils/` | 通用工具函数 |

### 4.3 API 设计规范

- 使用 RESTful 风格
- 版本前缀: `/api/v1`
- 响应格式: JSON
- 状态码遵循 HTTP 标准

### 4.4 数据库配置

#### SQLite WAL 并行模式

项目使用 SQLite 作为数据库，启用 WAL (Write-Ahead Logging) 模式以支持并行读写：

```python
# app/core/database.py
from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "sqlite:///./data/app.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={
        "check_same_thread": False,  # 允许多线程访问
        "timeout": 30,               # 连接超时时间
    },
    pool_pre_ping=True,
)

# 启用 WAL 模式和性能优化
@event.listens_for(engine, "connect")
def set_sqlite_pragma(dbapi_connection, connection_record):
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA journal_mode=WAL")       # WAL 模式
    cursor.execute("PRAGMA synchronous=NORMAL")     # 同步模式
    cursor.execute("PRAGMA cache_size=-64000")      # 64MB 缓存
    cursor.execute("PRAGMA foreign_keys=ON")        # 外键约束
    cursor.execute("PRAGMA busy_timeout=5000")      # 忙等待超时
    cursor.close()

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
```

#### WAL 模式优势

| 特性 | 说明 |
|-----|------|
| 并行读取 | 多个读操作可以同时进行 |
| 读写并行 | 读操作不会阻塞写操作 |
| 更好的并发 | 适合 Web 应用多用户场景 |
| 崩溃恢复 | 更可靠的崩溃恢复机制 |

#### 数据库文件结构

```
backend/
└── data/
    ├── app.db          # 主数据库文件
    ├── app.db-wal      # WAL 日志文件
    └── app.db-shm      # 共享内存文件
```

---

## 5. 前端架构

### 5.1 组件架构

```
┌─────────────────────────────────────┐
│            Pages (页面)              │  ← 路由对应的页面组件
├─────────────────────────────────────┤
│         Components (组件)            │  ← 可复用的 UI 组件
├─────────────────────────────────────┤
│           Hooks (钩子)               │  ← 状态和逻辑复用
├─────────────────────────────────────┤
│         Services (服务)              │  ← API 调用封装
└─────────────────────────────────────┘
```

### 5.2 状态管理
- 局部状态: React useState/useReducer
- 全局状态: React Context (或 Zustand)

### 5.3 样式方案
- 使用 Tailwind CSS 实用类
- 支持响应式设计
- 支持暗色模式 (可选)

---

## 6. 数据流

### 6.1 请求流程

```
用户操作 → React 组件 → API Service → HTTP 请求
                                          ↓
                                     FastAPI Router
                                          ↓
                                     Service 层
                                          ↓
                                     数据库操作
                                          ↓
                                     返回响应
                                          ↓
用户界面 ← React 组件 ← API Service ← HTTP 响应
```

### 6.2 数据格式

**请求示例:**
```json
{
  "field1": "value1",
  "field2": "value2"
}
```

**响应示例:**
```json
{
  "code": 200,
  "message": "success",
  "data": {}
}
```

---

## 7. 部署架构

### 7.1 开发环境

```
┌──────────────┐     ┌──────────────┐
│   Frontend   │────▶│   Backend    │
│  :5173       │     │  :8000       │
└──────────────┘     └──────────────┘
                           │
                           ▼
                     ┌──────────────┐
                     │ SQLite (WAL) │
                     └──────────────┘
```

### 7.2 生产环境

```
┌──────────────┐     ┌──────────────┐     ┌──────────────┐
│    Nginx     │────▶│   Frontend   │     │   Backend    │
│  (反向代理)   │     │  (静态文件)   │     │  (API 服务)   │
└──────────────┘     └──────────────┘     └──────────────┘
                                                │
                                                ▼
                                         ┌──────────────┐
                                         │ SQLite (WAL) │
                                         └──────────────┘
```

> 注: SQLite WAL 模式在中小规模应用中表现优异，适合单服务器部署。如需水平扩展，可迁移至 PostgreSQL。

---

## 8. 安全策略

### 8.1 认证授权
- JWT Token 认证 (规划)
- 基于角色的访问控制 (规划)

### 8.2 数据安全
- 密码加密存储
- 敏感数据脱敏
- HTTPS 传输加密

### 8.3 接口安全
- CORS 跨域配置
- 请求频率限制 (规划)
- 输入数据验证

---

## 9. 性能优化

### 9.1 前端优化
- 代码分割 (Code Splitting)
- 懒加载 (Lazy Loading)
- 资源压缩

### 9.2 后端优化
- 数据库索引优化
- 查询缓存 (规划)
- 异步处理

---

## 10. 参考文档

- [PRD 需求文档](./PRD.md)
- [任务文档](./TASK.md)
- [测试用例文档](./TEST_CASES.md)
- [FastAPI 官方文档](https://fastapi.tiangolo.com/)
- [React 官方文档](https://react.dev/)
- [Tailwind CSS 文档](https://tailwindcss.com/docs)
