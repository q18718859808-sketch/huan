# 检查Python和pip安装状态

# 检查Python是否安装
Write-Host "检查Python安装..."
$pythonPath = where python
if ($pythonPath -eq $null) {
    Write-Host "Python未安装，请先安装Python 3.7或更高版本"
    exit 1
} else {
    Write-Host "Python已安装: $pythonPath"
    python --version
}

# 检查pip是否安装
Write-Host "检查pip安装..."
$pipPath = where pip
if ($pipPath -eq $null) {
    Write-Host "pip未安装"
    exit 1
} else {
    Write-Host "pip已安装: $pipPath"
    pip --version
}

Write-Host "检查完成！"
