# 实施计划

- [ ] 1. 创建测试脚本文件结构
   - 在 `services` 目录下创建 `test.py` 文件
   - 导入 `asyncio`、`os`、`sys` 等必要标准库
   - 从 `services.gemini_service` 导入 `GeminiService` 类
   - _需求：1_

- [ ] 2. 实现测试逻辑
   - 定义异步 `main` 函数作为测试入口
   - 在 `main` 函数中初始化 `GeminiService` 实例
   - 调用 `service.generate_content("Hello, Gemini!")` 发送测试请求
   - _需求：1.1, 1.2_

- [ ] 3. 添加结果处理与错误捕获
   - 接收 API 响应并打印返回的文本内容到控制台
   - 使用 `try-except` 块包裹调用逻辑
   - 捕获并打印所有异常信息，以便调试 API 密钥或网络问题
   - _需求：1.3, 1.4_

- [ ] 4. 配置脚本入口
   - 添加 `if __name__ == "__main__":` 代码块
   - 使用 `asyncio.run(main())` 运行异步主函数
   - 确保脚本执行完毕后进程能够正常退出
   - _需求：1.5_
