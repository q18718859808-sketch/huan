# 脚本使用指南

本项目包含多个脚本文件，用于简化开发和测试流程。以下是每个脚本的详细说明和使用方法。

## Windows系统

### 1. start.bat
- **用途**: 一键启动后端服务
- **使用方法**: 
  - 双击`start.bat`文件运行
  - 或在命令提示符中运行`start.bat`
- **功能**: 
  - 自动创建虚拟环境（如果不存在）
  - 激活虚拟环境
  - 安装项目依赖
  - 启动Flask应用

### 2. start_project.bat
- **用途**: 一键启动整个项目（后端服务、API测试页面、前端页面）
- **使用方法**: 
  - 双击`start_project.bat`文件运行
- **功能**: 
  - 自动启动后端服务
  - 打开API测试页面
  - 启动前端页面

### 3. open_test_page.bat
- **用途**: 在默认浏览器中打开API测试页面
- **使用方法**: 
  - 双击`open_test_page.bat`文件运行
  - 或在命令提示符中运行`open_test_page.bat`
- **功能**: 
  - 检查`test_api.html`文件是否存在
  - 使用默认浏览器打开测试页面

### 4. check_python.ps1
- **用途**: 检查Python安装和PATH配置
- **使用方法**: 
  - 双击`check_python.ps1`文件运行
  - 或在PowerShell中运行`.\check_python.ps1`
- **功能**: 
  - 检测Python安装路径
  - 显示Python版本信息

### 5. setup_env.ps1
- **用途**: 环境设置脚本，检查Python和pip安装并安装项目依赖
- **使用方法**: 
  - 双击`setup_env.ps1`文件运行
  - 或在PowerShell中运行`.\setup_env.ps1`
- **功能**: 
  - 验证Python和pip安装
  - 安装项目依赖

### 6. run_backend.ps1
- **用途**: 使用PowerShell启动后端服务
- **使用方法**: 
  - 双击`run_backend.ps1`文件运行
  - 或在PowerShell中运行`.
un_backend.ps1`
- **功能**: 
  - 自动创建虚拟环境（如果不存在）
  - 激活虚拟环境
  - 安装项目依赖
  - 启动Flask应用

### 7. start_backend.ps1
- **用途**: 后端服务启动脚本，确保环境配置正确。
- **使用方法**:
  - 双击`start_backend.ps1`文件运行
  - 或在PowerShell中运行`.\start_backend.ps1`
- **功能**:
  - 检查Python和pip安装
  - 安装项目依赖
  - 启动Flask应用

### 7. open_test_page.ps1
- **用途**: 使用PowerShell在默认浏览器中打开API测试页面
- **使用方法**: 
  - 双击`open_test_page.ps1`文件运行
  - 或在PowerShell中运行`.
open_test_page.ps1`
- **功能**: 
  - 检查`test_api.html`文件是否存在
  - 使用默认浏览器打开测试页面

## 文档

### GEMINI_API_KEY_GUIDE.md
- **用途**：提供获取和配置Gemini API密钥的详细说明
- **使用方法**：使用文本编辑器打开查看
- **功能**：指导用户如何获取Gemini API密钥并正确配置后端服务

## Mac/Linux系统

### 1. start.sh
- **用途**: 一键启动后端服务
- **使用方法**: 
  - 在终端中运行`./start.sh`
  - 如果提示权限不足，先运行`chmod +x start.sh`
- **功能**: 
  - 自动创建虚拟环境（如果不存在）
  - 激活虚拟环境
  - 安装项目依赖
  - 启动Flask应用

### 2. 其他脚本
- Mac/Linux系统用户可以参考Windows系统的PowerShell脚本逻辑，在终端中手动执行相应命令。

## 注意事项

1. 运行任何脚本前，请确保已正确安装Python并添加到系统PATH。
2. 首次运行`start.bat`或`run_backend.ps1`时，会自动创建虚拟环境并安装依赖，可能需要一些时间。
3. 如果脚本运行失败，请检查终端输出的错误信息，并根据提示解决问题。
4. 在生产环境中，请勿使用这些开发脚本，应使用专业的部署方案。