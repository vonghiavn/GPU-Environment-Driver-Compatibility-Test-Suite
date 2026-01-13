from core.base_test import BaseTest
from core.test_result import TestResult
from utils.command_runner import run_cmd

class MissingDriverTest(BaseTest):
    name = "missing_driver_handling"

    def run(self):
        try:
            run_cmd(["nvidia-smi"])
            return TestResult(self.name, True)
        except FileNotFoundError:
            return TestResult(
                self.name,
                False,
                error="NVIDIA driver not installed"
            )
