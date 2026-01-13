from core.base_test import BaseTest
from core.test_result import TestResult
from utils.command_runner import run_cmd
from utils.parser import parse_cuda_version

class PyTorchCUDATest(BaseTest):
    name = "pytorch_cuda_mismatch"

    def run(self):
        try:
            import torch

            torch_cuda = torch.version.cuda
            torch_gpu = torch.cuda.is_available()

            smi_output = run_cmd(["nvidia-smi"])
            driver_cuda = parse_cuda_version(smi_output)

            if torch_cuda and driver_cuda:
                if float(torch_cuda) > float(driver_cuda):
                    return TestResult(
                        self.name,
                        False,
                        error=f"PyTorch CUDA {torch_cuda} > Driver CUDA {driver_cuda}"
                    )

            return TestResult(
                self.name,
                True,
                details={
                    "torch_cuda": torch_cuda,
                    "cuda_available": torch_gpu
                }
            )
        except ImportError:
            return TestResult(self.name, False, error="PyTorch not installed")
        except Exception as e:
            return TestResult(self.name, False, error=str(e))
