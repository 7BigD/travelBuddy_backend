# 需求文档：同步 Pydantic Schemas 与 Supabase SQL 定义

## 引言
当前后端的 Pydantic Schemas 与 Supabase 数据库中的表定义存在严重不一致，导致 API 调用失败。本需求旨在根据 `Supabase.sql` 文件，全面修正所有相关的 Schemas，确保数据交互的正确性。

## 需求

### 需求 1: 修正 Trip Schema

**用户故事：** 作为开发者，我希望 Trip Schema 与 `trips` 表结构一致，以便正确读写数据。

#### 验收标准
1. **字段匹配**：
   - `TripCreate` 和 `TripUpdate` 应包含 `title` (可使用 alias `name` 兼容前端), `destination`, `start_date`, `end_date`。
   - 移除数据库中不存在的 `description` 和 `session_id` 字段。
2. **响应结构**：
   - `TripResponse` 应包含 `id`, `title` (alias `name`), `destination`, `start_date`, `end_date`, `created_at`。
   - 移除数据库中不存在的 `updated_at` 字段。

### 需求 2: 修正 Favorite Schema

**用户故事：** 作为开发者，我希望 Favorite Schema 与 `favorites` 表结构一致，以便正确存储收藏内容。

#### 验收标准
1. **字段匹配**：
   - `FavoriteCreate` 应包含 `url`, `trip_id` (可选), `title` (可选), `description` (可选)。
2. **响应结构**：
   - `FavoriteResponse` 应包含 `id`, `trip_id`, `url`, `title`, `description`, `parsed_content`, `created_at`。

### 需求 3: 修正 LiveInteraction Schema

**用户故事：** 作为开发者，我希望 LiveInteraction Schema 与 `live_interactions` 表结构一致，以便正确记录用户交互。

#### 验收标准
1. **字段映射**：
   - `input_content` 映射为 `content` (或使用 alias)。
   - `response_content` 映射为 `response` (或使用 alias)。
2. **类型修正**：
   - `id` 字段类型应从 `int` 修改为 `str` (UUID)。
3. **字段增删**：
   - 添加 `trip_id` 和 `metadata` 字段。
   - 移除数据库中不存在的 `updated_at` 字段。

### 需求 4: 修正 TravelBook Schema

**用户故事：** 作为开发者，我希望 TravelBook Schema 与 `travel_books` 表结构一致，以便正确存储生成的路书。

#### 验收标准
1. **重构结构**：
   - Schema 应主要包含 `trip_id`, `content` (JSON 类型), `generated_by`。
2. **清理字段**：
   - 移除 `title`, `description`, `cover_image_url` 等非数据库列字段（假设这些数据存储在 `content` JSON 中）。

### 需求 5: 修正 TripPlan Schema

**用户故事：** 作为开发者，我希望 TripPlan Schema 与 `trip_plans` 表结构一致，以便正确存储旅行计划。

#### 验收标准
1. **重构结构**：
   - Schema 应主要包含 `trip_id`, `plan_content` (JSON 类型), `model`。
2. **清理字段**：
   - 移除 `day_number`, `start_time`, `end_time` 等非数据库列字段（假设这些数据存储在 `plan_content` JSON 中）。
