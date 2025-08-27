# 打开API测试页面
Write-Host "正在打开API测试页面..." -ForegroundColor Green

# 获取当前目录
$currentDir = Get-Location
$testPagePath = Join-Path -Path $currentDir -ChildPath "test_api.html"

# 检查文件是否存在
if (Test-Path $testPagePath) {
    Write-Host "找到测试页面: $testPagePath" -ForegroundColor Yellow
    Write-Host "正在使用默认浏览器打开..." -ForegroundColor Yellow
    
    # 使用默认浏览器打开HTML文件
    Start-Process $testPagePath
} else {
    Write-Host "错误: 未找到测试页面文件 $testPagePath" -ForegroundColor Red
    Write-Host "请确保在项目根目录运行此脚本。" -ForegroundColor Yellow
}

# 暂停以便用户查看结果
Write-Host "`n按任意键退出..."
$host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")