@echo off
echo ==========================================
echo Instalando AquaClara - entorno local
echo ==========================================
python -m venv venv
call venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
if not exist .env copy .env.example .env
echo.
echo Instalacion terminada. Ahora ejecuta run_aquaclara_windows.bat
pause
