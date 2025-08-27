@echo off

echo 激活虚拟环境...
call venv\Scripts\activate.bat

echo 启动 Flask 应用...
python app.py

echo 按任意键退出...
pause