@echo off
chcp 65001 >nul
cd /d "%~dp0"

REM Cap nhat ma QR khi can trien khai
REM py ..\trien_khai\tao_qr.py

echo Dang khoi dong ung dung Nhom 5...
echo http://localhost:8506

python -m streamlit run app.py --server.port 8506
pause