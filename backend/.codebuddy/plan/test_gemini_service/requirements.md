# 需求文档

## 引言
本项目旨在创建一个简单的测试脚本，用于验证 `GeminiService` 是否能够正确连接到 Google Gemini API 并生成内容。这将帮助开发者快速确认服务配置和 API 密钥是否有效。

## 需求

### 需求 1：创建测试脚本

**用户故事：** 作为一名开发者，我想要一个独立的测试脚本，以便验证 `GeminiService` 是否正常工作，而无需启动整个后端应用。

#### 验收标准

1. WHEN 运行 `test.py` 脚本时 THEN 系统 SHALL 初始化 `GeminiService`。
2. WHEN `GeminiService` 初始化后 THEN 系统 SHALL 调用 `generate_content` 方法，传入一个简单的提示词（例如 "Hello, Gemini!"）。
3. IF 调用成功 THEN 系统 SHALL 在控制台打印 Gemini 返回的响应文本。
4. IF 调用失败（例如 API 密钥错误或网络问题） THEN 系统 SHALL 捕获异常并在控制台打印错误信息。
5. WHEN 脚本运行结束时 THEN 系统 SHALL 显式退出，不挂起进程。
