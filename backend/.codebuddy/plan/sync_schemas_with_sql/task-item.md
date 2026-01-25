# 实施计划

- [ ] 1. 同步 `trips` 相关的 Pydantic Schemas
  - 更新 `TripCreate` / `TripUpdate` 字段并处理 `title` 与 `name` 的 alias 兼容
  - 调整 `TripResponse` 字段与 SQL 列匹配
  - _需求：1.1、1.2_

- [ ] 2. 同步 `favorites` 相关的 Pydantic Schemas
  - 更新 `FavoriteCreate` / `FavoriteResponse` 字段与 SQL 列匹配
  - 确认可选字段（`trip_id`、`title`、`description`）的默认值与类型
  - _需求：2.1、2.2_

- [ ] 3. 同步 `live_interactions` 相关的 Pydantic Schemas
  - 将 `input_content` / `response_content` 与 SQL 列 `content` / `response` 建立 alias
  - 修正 `id` 为 UUID 字符串类型并补充 `trip_id` / `metadata`
  - 移除 `updated_at` 相关字段
  - _需求：3.1、3.2、3.3_

- [ ] 4. 同步 `travel_books` 相关的 Pydantic Schemas
  - 重构 Schema 字段为 `trip_id`、`content`、`generated_by`
  - 移除 SQL 中不存在的展示字段
  - _需求：4.1、4.2_

- [ ] 5. 同步 `trip_plans` 相关的 Pydantic Schemas
  - 重构 Schema 字段为 `trip_id`、`plan_content`、`model`
  - 移除 SQL 中不存在的细分字段
  - _需求：5.1、5.2_
