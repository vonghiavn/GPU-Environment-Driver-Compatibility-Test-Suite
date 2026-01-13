import sys

from tests.test_driver import DriverCompatibilityTest
from tests.test_pytorch import PyTorchCUDATest
from tests.test_gpu_detect import GPUDetectionTest
from tests.test_error_case import MissingDriverTest
from report import generate_report


def main():
    # Danh sách test cases (test plan)
    tests = [
        DriverCompatibilityTest(),
        PyTorchCUDATest(),
        GPUDetectionTest(),
        MissingDriverTest()
    ]

    results = []

    # Execute tests
    for test in tests:
        result = test.run()
        results.append(result)

    # Generate report (print + save file)
    generate_report(results, save=True)

    # Exit code for CI/CD
    # 0 = all tests passed
    # 1 = at least one test failed
    failed_count = sum(1 for r in results if not r.passed)
    sys.exit(1 if failed_count > 0 else 0)


if __name__ == "__main__":
    main()
