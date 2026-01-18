目录结构解释
```
backend/
├── main.py                # 入口文件，注册路由，CORS配置
├── config.py              # 环境变量加载 (SUPABASE_URL, GEMINI_KEY)
├── dependencies.py        # 依赖注入 (如: get_current_user_id)
├── database.py            # DB 连接池 (Async Engine)
├── models/                # 数据库模型 (SQLModel/Pydantic) 对应 DB Schema
│   ├── link.py
│   ├── poi.py
│   ├── destination.py
│   └── trip.py
├── schemas/               # API 交互模型 (Request/Response Bodies) 对应 API Spec
│   ├── common.py
│   └── ...
├── services/              # 业务逻辑层 (纯 Python 逻辑，不含 HTTP)
│   ├── gemini_service.py  # 封装 Gemini 调用
│   └── scraper_service.py # 简单的网页抓取
├── routers/               # 路由层 (Controller)
│   ├── inbox.py
│   ├── library.py
│   ├── planner.py
│   └── live.py
└── utils/                 # 工具类
```