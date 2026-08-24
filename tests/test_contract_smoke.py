import importlib.util
from pathlib import Path
import sys
import unittest


MODULE_PATH = Path(__file__).resolve().parents[1] / "src" / "warehouse_voice_command_orchestrator.py"


def load_module():
    spec = importlib.util.spec_from_file_location("core_module_under_test", MODULE_PATH)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


class ContractSmokeTest(unittest.TestCase):
    def test_demo_payload_satisfies_documented_contract(self):
        module = load_module()
        payload = module.demo_payload()
        self.assertEqual(module.validate_contract(payload), [])

    def test_demo_report_exposes_quality_gate(self):
        module = load_module()
        report = module.run_demo()
        self.assertEqual(report.project_name, module.PROJECT_NAME)
        self.assertGreater(report.sample_count, 0)
        self.assertIn(report.quality_gate, {"pass", "watch", "investigate"})


if __name__ == "__main__":
    unittest.main()
