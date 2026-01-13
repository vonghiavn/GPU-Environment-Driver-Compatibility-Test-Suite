import json
from datetime import datetime
import os

def generate_report(results, save=True):
    report = {
        "summary": {
            "total": len(results),
            "passed": sum(1 for r in results if r.passed),
            "failed": sum(1 for r in results if not r.passed)
        },
        "tests": [r.to_dict() for r in results]
    }

    # Print to console
    print(json.dumps(report, indent=2))

    if save:
        os.makedirs("reports", exist_ok=True)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"reports/gpu_env_report_{timestamp}.json"

        with open(filename, "w") as f:
            json.dump(report, f, indent=2)

        print(f"\nReport saved to: {f"reports/gpu_env_report_{timestamp}.json"}")
