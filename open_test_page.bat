@echo off
REM 打开API测试页面

echo 正在打开API测试页面...

REM 获取当前目录
cd /d %~dp0
set "TEST_PAGE=%cd%\test_api.html"

REM 检查文件是否存在
if exist "%TEST_PAGE%" (
    echo 找到测试页面: %TEST_PAGE%
    echo 正在使用默认浏览器打开...
    start "" "%TEST_PAGE%"
) else (
    echo 错误: 未找到测试页面文件 %TEST_PAGE%
    echo 请确保在项目根目录运行此脚本。
    pause
    exit /b 1
)

echo.
echo 测试页面已打开，请在浏览器中查看。
pause