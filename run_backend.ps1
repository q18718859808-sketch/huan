# 启动AI小说生成后端服务
Write-Host "正在启动AI小说生成后端服务..." -ForegroundColor Green

# 检查是否存在虚拟环境，如果不存在则创建
if (-not (Test-Path "venv")) {
    Write-Host "未检测到虚拟环境，正在创建..." -ForegroundColor Yellow
    python -m venv venv
    
    if ($LASTEXITCODE -ne 0) {
        Write-Host "创建虚拟环境失败，请确保Python已正确安装并添加到PATH。" -ForegroundColor Red
        $host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
        exit 1
    }
    
    Write-Host "虚拟环境创建成功。" -ForegroundColor Green
}

# 激活虚拟环境
Write-Host "正在激活虚拟环境..." -ForegroundColor Yellow
try {
    .\venv\Scripts\Activate.ps1
} catch {
    Write-Host "激活虚拟环境失败: $_" -ForegroundColor Red
    $host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
    exit 1
}

# 检查是否需要安装依赖
$requirementsFile = "requirements.txt"
$venvLibPath = "venv\Lib\site-packages"

# 简单检查是否有已安装的包
if (-not (Test-Path $venvLibPath) -or (Get-ChildItem $venvLibPath -Force | Measure-Object).Count -eq 0) {
    Write-Host "正在安装项目依赖..." -ForegroundColor Yellow
    pip install -r $requirementsFile
    
    if ($LASTEXITCODE -ne 0) {
        Write-Host "安装依赖失败。" -ForegroundColor Red
        $host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
        exit 1
    }
    
    Write-Host "依赖安装成功。" -ForegroundColor Green
}

# 启动Flask应用
Write-Host "正在启动Flask应用..." -ForegroundColor Yellow
python app.py

# 暂停以便用户查看结果
$host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")