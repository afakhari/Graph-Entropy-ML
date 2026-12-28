import csv
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
import torch

class ExportTest(unittest.TestCase):
    def test_legacy_and_macro_metrics(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for strategy, values in (("legacy", {"f1/test": [[.6,.8]]}),
                                     ("new", {"f1/test": [[.6,.8]], "macro_f1/test": [[.4,.6]], "macro_f1/val": [[.3,.5]]})):
                folder = root / strategy / "seed_42" / "run"
                folder.mkdir(parents=True)
                torch.save(values, folder / "acquisition_curve_metrics.pt")
            subprocess.run([sys.executable, str(Path(__file__).with_name("export_results.py")), str(root)], check=True)
            with (root / "summary_final_auc.csv").open(newline="") as f:
                rows = {(r["strategy"],r["metric"]):r for r in csv.DictReader(f)}
            self.assertNotIn(("legacy","macro_f1/test"),rows)
            self.assertAlmostEqual(float(rows["new","macro_f1/test"]["final_mean"]),.6)
            self.assertAlmostEqual(float(rows["new","macro_f1/test"]["normalized_auc_mean"]),.5)
            self.assertAlmostEqual(float(rows["legacy","f1/test"]["normalized_auc_mean"]),.7)
            self.assertTrue((root / "macro_f1_test.png").is_file())
            self.assertTrue((root / "macro_f1_val.png").is_file())

if __name__ == "__main__":
    unittest.main()
