# Created and owned by Shoukhin.
import unittest,json,copy,tempfile
from pathlib import Path
from unittest.mock import patch,MagicMock
from core import run
E=json.loads(Path(__file__).with_name("example.json").read_text())
class Tests(unittest.TestCase):
    def test_select(self):
        self.assertEqual(run(E)["recommended"],"gpu-b")
    def test_protect(self):
        self.assertIn("protected_workload",run(E)["gpus"][0]["reasons"])
    def test_stale(self):
        d=copy.deepcopy(E);d["gpus"][1]["at"]=1;self.assertIsNone(run(d)["recommended"])
    def test_reserve(self):
        self.assertIsNone(run(dict(E,reserve_mb=10000))["recommended"])
    def test_duplicate(self):
        self.assertRaises(ValueError,run,dict(E,gpus=E["gpus"]*2))
    def test_collector(self):
        from core import collect
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/"nvidia-smi";p.touch()
            with patch("core.subprocess.run",return_value=MagicMock(stdout="0, 12000, 1000\n")):self.assertFalse(collect(p)["gpus"][0]["eligible"])
