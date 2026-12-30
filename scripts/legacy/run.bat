@echo off
setlocal
cd /d "%~dp0..\.."
if not exist ".venv\Scripts\python.exe" (echo Run install.bat first.& exit /b 1)
set CUDA_VISIBLE_DEVICES=-1
set WANDB_MODE=disabled
set MPLBACKEND=Agg
set "SEEDS=42"
set "STEPS=5"
if /i "%~1"=="full" (
  set "SEEDS=42 43 44"
  set "STEPS=20"
)
for /f %%T in ('.venv\Scripts\python.exe -c "import datetime; print(datetime.datetime.now().isoformat(timespec='microseconds').replace(':','-'))"') do set "STAMP=%%T"
if not defined STAMP exit /b 1
set "OUT=results_entropy/%STAMP%"
.venv\Scripts\python.exe test_entropy_scores.py
if errorlevel 1 exit /b 1
for %%S in (random aleatoric_propagated predictive_entropy local_graph_entropy graph_entropy_variation) do (
  for %%R in (%SEEDS%) do (
    echo Running %%S seed %%R
    .venv\Scripts\python.exe main.py model=gcn data=cora_ml acquisition_strategy=%%S data.root=./data data.num_splits=1 model.num_inits=1 model.trainer.use_gpu=False model.trainer.max_epochs=100 acquisition_strategy.num_steps=%STEPS% seed=%%R wandb.disable=True print_summary=True output_base_dir=%OUT%/%%S/seed_%%R
    if errorlevel 1 exit /b 1
  )
)
.venv\Scripts\python.exe export_results.py "%OUT%"
if errorlevel 1 exit /b 1
echo Completed. Outputs: %OUT%
exit /b 0
