# 如何获取和配置Gemini API密钥

## 获取Gemini API密钥

1. 访问 [Google AI Studio](https://aistudio.google.com/)
2. 登录您的Google账户
3. 点击"Get API key"按钮
4. 选择一个项目或创建一个新项目
5. 复制生成的API密钥

## 配置后端服务

1. 将 `.env.example` 文件重命名为 `.env`
2. 在 `.env` 文件中填入您的实际Gemini API密钥：
   ```
   GEMINI_API_KEY=your_actual_gemini_api_key_here
   ```
3. 启动后端服务

## 注意事项

- 请妥善保管您的API密钥，不要将其泄露给他人
- 如果怀疑API密钥已泄露，请立即在Google AI Studio中重新生成
- 本项目默认使用`gemini-pro`模型，您可以在前端选择其他支持的模型