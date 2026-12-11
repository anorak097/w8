@echo off
cd /d "%~dp0"
python -m venv venv || goto :err
call venv\Scripts\activate.bat
pip install tensorflow tf_keras opencv-python pillow pyserial pyinstaller || goto :err
pyinstaller --noconfirm --windowed --name AI_Visual --collect-all tensorflow --collect-all tf_keras app.py || goto :err
powershell -NoProfile -Command "$s=(New-Object -ComObject WScript.Shell).CreateShortcut((Join-Path $PWD 'AI_Visual.lnk')); $s.TargetPath=(Join-Path $PWD 'dist\AI_Visual\AI_Visual.exe'); $s.WorkingDirectory=(Join-Path $PWD 'dist\AI_Visual'); $s.Save()"
echo Done: dist\AI_Visual\AI_Visual.exe
pause
exit /b 0
:err
echo Build failed. See messages above.
pause