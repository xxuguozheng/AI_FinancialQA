@echo off
chcp 65001 >nul 2>&1

:: 国有金融运营分析与智能决策系统一键启动脚本
:: 适用于Windows系统

echo.
echo 国有金融运营分析与智能决策系统
echo ========================================
echo 正在启动应用...

:: 检查Python是否安装
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo 错误：未检测到Python。请先安装Python 3.8或更高版本。
    pause
    exit /b 1
)

:: 检查依赖是否已安装
echo 检查依赖...
pip list | findstr "streamlit langchain chromadb dashscope pyyaml" >nul 2>&1
if %errorlevel% neq 0 (
    echo 安装依赖中...
    pip install -r requirements.txt
    if %errorlevel% neq 0 (
        echo 错误：依赖安装失败。
        pause
        exit /b 1
    )
    echo 依赖安装完成。
)

:: 启动应用
echo 启动Streamlit应用...
streamlit run app.py

pause