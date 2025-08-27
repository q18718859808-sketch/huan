# AI小说创作助手后端

这是一个为AI小说创作助手前端提供的简单后端服务，使用Python Flask框架构建。

## 功能特性

- AI内容生成接口
- 批量章节生成
- 章节保存功能
- 支持Google Gemini API

## 项目结构

```
ai-novel-backend/
├── app.py              # Flask应用主文件，包含所有API端点的实现
├── requirements.txt     # 项目依赖列表，使用pip安装
├── .env                # 环境变量配置文件，存储API密钥等敏感信息
├── .env.example        # 环境变量配置文件示例
├── README.md           # 项目说明文档
├── SCRIPTS_GUIDE.md    # 脚本使用详细指南
├── GEMINI_API_KEY_GUIDE.md  # Gemini API密钥获取和配置指南
├── start.bat           # Windows系统的一键启动脚本
├── start.sh            # Mac/Linux系统的一键启动脚本
├── check_python.ps1    # Python安装检查脚本，帮助验证Python环境
├── run_backend.ps1     # 后端服务启动脚本，自动创建虚拟环境并安装依赖
├── open_test_page.ps1  # API测试页面打开脚本，方便快速测试API (PowerShell)
├── open_test_page.bat  # API测试页面打开脚本，方便快速测试API (批处理)
├── start_project.bat   # 项目启动脚本，一键启动整个项目
└── test_api.html       # API测试页面，提供图形化界面测试所有API端点
```

有关所有脚本的详细使用说明，请参阅 [SCRIPTS_GUIDE.md](SCRIPTS_GUIDE.md)。

## 安装与运行

1. 检查Python安装
   - 双击项目根目录下的 `check_python.ps1` 文件，或在PowerShell中运行 `\.\check_python.ps1` 命令
   - 脚本将自动检测Python是否已安装以及是否已正确添加到系统PATH环境变量中
   - 如果Python未安装，请先安装Python 3.7或更高版本

2. 创建虚拟环境（如果尚未创建）
   - 在项目根目录下运行 `python -m venv venv`

3. 激活虚拟环境
   - Windows: `venv\Scripts\activate`
   - Mac/Linux: `source venv/bin/activate`

4. 安装依赖
   - 运行 `pip install -r requirements.txt`
   - 或者双击项目根目录下的 `setup_env.ps1` 文件，该脚本会自动检查Python和pip安装并安装项目依赖

5. 配置环境变量
   - 将 `.env.example` 文件重命名为 `.env`
   - 在 `.env` 文件中填入你的实际Gemini API密钥：`GEMINI_API_KEY=your_actual_gemini_api_key_here`
   - 有关如何获取和配置Gemini API密钥的详细说明，请参阅 [GEMINI_API_KEY_GUIDE.md](GEMINI_API_KEY_GUIDE.md)

6. 启动项目
   - **推荐方式**：双击项目根目录下的 `start_project.bat` 文件
     - 该脚本会自动启动后端服务、打开API测试页面和前端页面
   - **手动方式**：
     - 启动后端服务：
  - 双击项目根目录下的 `run_backend.ps1` 文件，或在PowerShell中运行 `\.\run_backend.ps1` 命令
  - 该脚本会自动检查并创建虚拟环境（如果尚未创建）、自动激活虚拟环境、检查并安装项目依赖（如果尚未安装）、启动Flask应用
  - 或者双击项目根目录下的 `start_backend.ps1` 文件，该脚本会自动检查Python和pip安装、安装项目依赖并启动Flask应用
  - 或者手动启动：确保虚拟环境已激活，运行 `python app.py`
     - 默认情况下，后端服务将在 `http://localhost:5000` 上运行
     - 如需更改端口，可在启动时设置PORT环境变量，例如：`PORT=8000 python app.py`

## API测试

为了方便验证后端服务是否正常工作，项目中包含了一个简单的API测试页面`test_api.html`。

使用方法:
1. 启动后端服务 (参考上方启动说明)
2. 使用以下任一方式打开测试页面:
   - 双击项目根目录下的`open_test_page.ps1`文件运行 (推荐用于PowerShell环境)
   - 双击项目根目录下的`open_test_page.bat`文件运行 (推荐用于命令提示符环境)
   - 在项目根目录打开PowerShell终端，运行:
     ```powershell
     .\open_test_page.ps1
     ```
   - 直接在浏览器中打开`test_api.html`文件
3. 点击页面中的各个测试按钮来验证不同API接口的功能

## API接口

### 1. AI内容生成
- **URL**: `/api/generate`
- **方法**: `POST`
- **描述**: 根据提供的提示词和上下文生成AI内容
- **请求参数**:
  ```json
  {
    "prompt": "写一个关于未来世界的科幻故事开头",
    "context": "在2087年的地球...",
    "title": "未来世界",
    "main_model": "gemini-pro",
    "preprocess_model": "gemini-pro"
  }
  ```
- **响应**:
  ```json
  {
    "success": true,
    "content": "在2087年的地球，人类已经掌握了时空穿梭技术..."
  }
  ```

### 2. 批量生成章节
- **URL**: `/api/batch-generate`
- **方法**: `POST`
- **描述**: 根据指定参数批量生成多个章节
- **请求参数**:
  ```json
  {
    "project_id": "proj_12345",
    "chapter_count": 5,
    "base_title": "星际探险",
    "prompt": "写一个关于宇宙探索的故事",
    "main_model": "gemini-pro",
    "word_count": 1000
  }
  ```
- **响应**:
  ```json
  {
    "success": true,
    "chapters": [
      {
        "chapter_id": "chap_001",
        "title": "星际探险 第1章",
        "content": "在遥远的未来，人类踏上了星际探索的征程..."
      }
    ]
  }
  ```

### 3. 保存章节
- **URL**: `/api/save-chapter`
- **方法**: `POST`
- **描述**: 保存章节内容到项目中
- **请求参数**:
  ```json
  {
    "title": "第一章：新的开始",
    "content": "这是一个激动人心的开始...",
    "project_id": "proj_12345",
    "chapter_id": "chap_001"
  }
  ```
- **响应**:
  ```json
  {
    "success": true,
    "message": "章节保存成功"
  }
  ```