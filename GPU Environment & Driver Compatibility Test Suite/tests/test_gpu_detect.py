from core.base_test import BaseTest
from core.test_result import TestResult
from utils.command_runner import run_cmd
from utils.parser import parse_gpu_list

class GPUDetectionTest(BaseTest):
    name = "gpu_detection"

    def run(self):
        try:
            output = run_cmd(["nvidia-smi", "-L"])
            gpus = parse_gpu_list(output)

            if not gpus:
                return TestResult(self.name, False, error="No GPU detected")

            return TestResult(
                self.name,
                True,
                details={
                    "gpu_count": len(gpus),
                    "gpus": gpus
                }
            )
        except Exception as e:
            return TestResult(self.name, False, error=str(e))
