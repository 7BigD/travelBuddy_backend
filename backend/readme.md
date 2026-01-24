# TravelBuddy Backend

旅行助手的后端服务，基于 FastAPI 提供旅行内容管理与行程生成能力。服务聚合用户收藏内容，结合 Gemini 生成多日旅行规划，并通过 Supabase 进行数据存储与查询。

## 功能特性
- 旅行计划生成：基于收藏内容生成多日行程
- 旅行内容管理：行程、旅行书、实时互动、收藏链接的 CRUD
- 收藏内容解析：抓取 URL 标题与描述
- 统一 API 前缀：`/api/*`

## 技术栈
- FastAPI
- Supabase
- Gemini API
- httpx + BeautifulSoup（网页内容解析）

## 目录结构
```
backend/
├── main.py
├── config.py
│
├── schemas/                 # API request / response
│   ├── trip.py
│   ├── favorite.py
│   ├── trip_plan.py
│   ├── live_interaction.py
│   └── travel_book.py
│
├── services/
│   ├── gemini_service.py
│   ├── scraper_service.py
│
├── routers/
│   ├── trips.py
│   ├── favorites.py
│   ├── trip_plans.py
│   ├── live_interactions.py
│   └── travel_books.py
│
└── utils/
    └── supabase.py

```

## 环境变量
在项目根目录创建 `.env`，并配置以下变量：
- `SUPABASE_URL`
- `SUPABASE_KEY`
- `GEMINI_KEY`

## 本地运行
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn backend.main:app --reload --port 8000
```

## 主要 API（示例）
- `POST /api/trip-plans/generate`：基于收藏内容生成行程
- `GET /api/trips`：旅行列表
- `POST /api/favorites`：新增收藏并解析内容
- `GET /api/travel-books`：旅行书列表
- `GET /api/live-interactions`：实时互动列表

## 运行流程概览
1. 客户端提交收藏链接或行程需求
2. 服务端抓取收藏内容并持久化
3. 调用 Gemini 生成多日行程规划
4. 将生成结果写入 Supabase 并返回