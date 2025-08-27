@echo off
setlocal

:: 设置当前目录为脚本所在目录
cd /d "%~dp0"

:: 启动后端服务
echo 正在启动后端服务...
start "后端服务" /min powershell -ExecutionPolicy Bypass -File "%~dp0run_backend.ps1"

:: 等待几秒让后端服务启动
timeout /t 5 /nobreak >nul

:: 打开API测试页面
echo 正在打开API测试页面...
powershell -ExecutionPolicy Bypass -File "%~dp0open_test_page.ps1"

:: 打开前端页面 (假设求.html在d:\目录下)
echo 正在打开前端页面...
set "frontend_path=d:\求.html"
if exist "%frontend_path%" (
    start "" "%frontend_path%"
) else (
    echo 警告: 未找到前端文件 %frontend_path%
)

echo.
echo 项目启动完成！
echo 后端服务已在后台运行
echo API测试页面和前端页面已打开
echo.
pause