"""CPU-only recovery for deterministic Cora-ML GCN runs; trusted local files only."""
import argparse
import csv
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import torch
from sklearn.metrics import f1_score
from omegaconf import OmegaConf
import hydra
from graph_al.data.build import get_dataset
from graph_al.model.build import get_model
from graph_al.utils.seed import set_seed
import main  # registers the original config resolver

def recover(folder, config):
    rng = set_seed(config)
    generator = torch.random.manual_seed(rng.integers(2**31))
    dataset = get_dataset(config.data, generator)
    model = get_model(config.model, dataset, generator).cpu()
    for path in sorted(folder.glob("model-*.ckpt")):
        suffix = path.name.removeprefix("model-")
        masks = torch.load(folder / ("masks-" + suffix), map_location="cpu", weights_only=True)
        for name, mask in masks.items():
            if mask.dtype != torch.bool or mask.shape != dataset.data.y.shape:
                raise ValueError(f"Invalid mask: {name}")
            setattr(dataset.data, name, mask)
        model.load_state_dict(torch.load(path, map_location="cpu", weights_only=True), strict=True)
        model.reset_cache()
        model.eval()
        with torch.no_grad():
            pred = model.predict(dataset.data, acquisition=True).get_predictions(propagated=True)
        if pred is None:
            raise ValueError("Missing predictions")
        split, init, step = map(int, suffix.removesuffix(".ckpt").split("-"))
        run = split * config.model.num_inits + init
        old = torch.load(folder / "acquisition_curve_metrics.pt", map_location="cpu", weights_only=True)
        for name in ("val", "test"):
            mask = masks["mask_" + name] & (dataset.data.y < dataset.data.num_classes)
            y, p = dataset.data.y[mask].cpu().numpy(), pred[mask].cpu().numpy()
            acc = float((y == p).mean())
            expected = float(old["accuracy/" + name][run][step])
            if abs(acc - expected) > 1e-6:
                raise ValueError(f"Accuracy mismatch {folder} {name}: {acc} vs {expected}")
            yield dict(folder=str(folder), checkpoint=path.name, split=name, accuracy=acc,
                       macro_f1=f1_score(y,p,labels=list(range(dataset.data.num_classes)),average="macro",zero_division=0))

def main_cli():
    p = argparse.ArgumentParser()
    p.add_argument("folder", type=Path)
    p.add_argument("--config", type=Path, required=True, help="Original resolved Hydra configuration")
    p.add_argument("--out", type=Path, required=True)
    a = p.parse_args()
    cfg = OmegaConf.load(a.config)
    OmegaConf.resolve(cfg)
    config = hydra.utils.instantiate(cfg, _convert_="object")
    if str(config.model.type_).lower() != "gcn" or config.model.dropout_at_eval:
        raise ValueError("Only deterministic GCN checkpoints supported")
    rows = list(recover(a.folder, config))
    if not rows:
        raise ValueError("No checkpoints found")
    with a.out.open("x", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

if __name__ == "__main__":
    main_cli()
