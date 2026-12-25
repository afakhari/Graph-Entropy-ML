@echo off
setlocal
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (echo Run install.bat first.& exit /b 1)
set CUDA_VISIBLE_DEVICES=-1
set WANDB_MODE=disabled
set MPLBACKEND=Agg
for %%S in (random aleatoric_propagated) do (
  .venv\Scripts\python.exe main.py model=gcn data=cora_ml acquisition_strategy=%%S data.root=./data data.num_splits=1 model.num_inits=1 model.trainer.use_gpu=False model.trainer.max_epochs=100 acquisition_strategy.num_steps=5 seed=42 wandb.disable=True print_summary=True output_base_dir=results/%%S
  if errorlevel 1 exit /b 1
)
.venv\Scripts\python.exe export_results.py results
exit /b %errorlevel%
