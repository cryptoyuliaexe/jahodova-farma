@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo ==============================================
echo   Tkinter Designer: Figma -^> gui.py
echo ==============================================
echo.
set "FIGMA_URL=https://www.figma.com/design/Jfd02BNKnOR2CVOPogDXBV/Untitled"
set /p "FIGMA_TOKEN=Vlozte Figma token (pravy klik mysou) a stlacte Enter: "
echo.
".venv\Scripts\tkdesigner.exe" "%FIGMA_URL%" "%FIGMA_TOKEN%" -o figma_gui
set "FIGMA_TOKEN="
echo.
if exist "figma_gui\build\gui.py" (
    echo HOTOVO: figma_gui\build\gui.py bol vytvoreny.
) else (
    echo Nieco sa nepodarilo - skopirujte chybu vyssie.
)
echo.
pause
