# 检查Python和pip安装脚本

# 检查Python是否安装
Write-Host "检查Python安装..."
python --version
if ($LASTEXITCODE -ne 0) {
    Write-Host "Python未安装，请先安装Python 3.7或更高版本"
    exit 1
}

# 检查pip是否安装
Write-Host "检查pip安装..."
pip --version
if ($LASTEXITCODE -ne 0) {
    Write-Host "pip未安装，正在尝试安装pip..."
    python -m ensurepip --upgrade
    if ($LASTEXITCODE -ne 0) {
        Write-Host "pip安装失败"
        exit 1
    }
}

# 安装项目依赖
Write-Host "安装项目依赖..."
pip install -r requirements.txt
if ($LASTEXITCODE -ne 0) {
    Write-Host "依赖安装失败"
    exit 1
}

Write-Host "环境设置完成！"
