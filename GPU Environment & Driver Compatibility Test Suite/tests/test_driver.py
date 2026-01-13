from core.base_test import BaseTest
from core.test_result import TestResult
from utils.command_runner import run_cmd
from utils.parser import parse_driver_version, parse_cuda_version

class DriverCompatibilityTest(BaseTest):
    name = "driver_cuda_compatibility"

    def run(self):
        try:
            output = run_cmd(["nvidia-smi"])
            driver = parse_driver_version(output)
            cuda = parse_cuda_version(output)

            if not driver:
                return TestResult(self.name, False, error="Driver version not detected")

            return TestResult(
                self.name,
                True,
                details={
                    "driver_version": driver,
                    "cuda_supported": cuda
                }
            )
        except Exception as e:
            return TestResult(self.name, False, error=str(e))
