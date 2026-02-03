# AGENTS.md - AI 代理开发指南

本文档为在此仓库中工作的 AI 编程代理提供指导规范。

## 项目概述

**Poly Whaling** - 全栈 Web 应用
- **前端:** React 18 + TypeScript + Vite + Tailwind CSS (Yarn)
- **后端:** FastAPI + SQLAlchemy + SQLite WAL 模式 (UV/Python 3.12+)

## 构建、检查和测试命令

### 前端 (`/frontend`)

```bash
cd frontend

# 开发
yarn dev                    # 启动开发服务器 http://localhost:5173

# 构建
yarn build                  # 生产构建 (tsc -b && vite build)
yarn preview                # 预览生产构建

# 代码检查
yarn lint                   # 运行 ESLint
```

### 后端 (`/backend`)

```bash
cd backend

# 开发
uv run uvicorn app.main:app --reload    # 启动服务器 http://localhost:8000

# 测试
uv run pytest                           # 运行所有测试
uv run pytest tests/test_file.py        # 运行单个测试文件
uv run pytest tests/test_file.py::test_function  # 运行单个测试函数
uv run pytest -v                        # 详细输出
uv run pytest -x                        # 遇到失败立即停止

# 依赖管理
uv add <package>            # 添加生产依赖
uv add --dev <package>      # 添加开发依赖
uv sync                     # 同步依赖
```

## 项目结构

```
poly-whaling/
├── frontend/               # React 前端
│   ├── src/
│   │   ├── App.tsx         # 根组件
│   │   ├── main.tsx        # 入口文件
│   │   ├── index.css       # 全局样式 (Tailwind)
│   │   ├── components/     # 可复用组件
│   │   ├── pages/          # 页面组件
│   │   ├── hooks/          # 自定义 Hooks
│   │   ├── services/       # API 服务
│   │   └── utils/          # 工具函数
│   └── package.json
│
├── backend/                # FastAPI 后端
│   ├── app/
│   │   ├── main.py         # FastAPI 入口
│   │   ├── api/routes/     # API 路由处理
│   │   ├── core/           # 配置、数据库设置
│   │   ├── models/         # SQLAlchemy ORM 模型
│   │   ├── schemas/        # Pydantic 数据模型
│   │   ├── services/       # 业务逻辑层
│   │   └── utils/          # 工具函数
│   ├── tests/              # 测试文件
│   └── pyproject.toml
│
└── docs/                   # 项目文档
```

## 代码风格规范

### TypeScript/React (前端)

**导入顺序** - React、第三方库、本地模块、样式
```typescript
import { useState, useEffect } from 'react'
import { SomeLib } from 'some-lib'
import { MyComponent } from './components/MyComponent'
import './styles.css'
```

**组件规范** - 使用函数组件 + Hooks，默认导出
```typescript
interface Props { title: string; count?: number }

function MyComponent({ title, count = 0 }: Props) {
  const [state, setState] = useState(false)
  return <div className="p-4 bg-white rounded-lg"><h1>{title}</h1></div>
}
export default MyComponent
```

**TypeScript 配置:**
- 严格模式启用
- 禁止未使用的变量/参数
- ES2020 目标
- React JSX 转换

**样式规范:**
- 使用 Tailwind CSS 工具类
- 响应式前缀: `sm:`, `md:`, `lg:`, `xl:`
- 暗色模式前缀: `dark:`

### Python (后端)

**导入顺序** - 标准库、第三方库、本地模块
```python
from typing import Optional
from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.user import UserCreate, UserResponse
from app.services.user import UserService
```

**命名规范:**
- `snake_case` - 变量、函数、模块
- `PascalCase` - 类、Pydantic 模型
- `UPPER_CASE` - 常量、配置项
- `_private` - 内部/私有函数

**类型提示** - 必须使用类型注解
```python
def get_user(user_id: int, db: Session = Depends(get_db)) -> UserResponse:
    """根据 ID 获取用户"""
    ...

async def create_item(data: ItemCreate) -> Item:
    """创建新项目"""
    ...
```

**Pydantic 模型:**
```python
from pydantic import BaseModel, Field

class UserCreate(BaseModel):
    email: str = Field(..., description="用户邮箱")
    name: str = Field(..., min_length=1, max_length=100)

class UserResponse(BaseModel):
    id: int
    email: str
    name: str

    class Config:
        from_attributes = True  # ORM 模式
```

**错误处理:**
```python
from fastapi import HTTPException, status

raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="未找到")
```

## 数据库

- **SQLite** WAL 模式，支持并发访问
- **位置:** `backend/data/app.db`
- 使用 SQLAlchemy ORM

```python
from app.core.database import get_db, Base

def my_route(db: Session = Depends(get_db)):
    ...
```

## API 设计

- RESTful 规范
- 版本前缀: `/api/v1`
- 响应格式: JSON
- 使用 Pydantic 进行请求/响应验证

## 重要注意事项

1. **禁止提交** `.env` 文件或数据库文件 (`*.db`)
2. **提交前运行测试**: `uv run pytest`
3. **类型完整** - TypeScript 和 Python 都使用严格类型
4. **遵循现有模式** - 创建新文件前先参考类似文件
5. **更新文档** - 保持 `docs/` 文件夹同步更新
