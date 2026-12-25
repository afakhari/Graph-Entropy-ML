@echo off
setlocal
cd /d "%~dp0"
py -3.11 -m venv .venv || goto fail
call .venv\Scripts\activate.bat || goto fail
python -m pip install --upgrade pip setuptools wheel || goto fail
python -m pip install -c constraints-windows.txt numpy Cython || goto fail
python -m pip install -c constraints-windows.txt torch torchvision --index-url https://download.pytorch.org/whl/cpu || goto fail
python -m pip install --only-binary=:all: torch-scatter -f https://data.pyg.org/whl/torch-2.3.0+cpu.html || goto fail
python -m pip install -c constraints-windows.txt --no-build-isolation -e . || goto fail
python -m pip check || goto fail
python -c "import torch, torch_geometric, graph_al; print('Imports OK')" || goto fail
echo Installation completed.
exit /b 0
:fail
echo Installation failed. See the error above. Python 3.11 and MSVC C++ Build Tools may be required.
exit /b 1
