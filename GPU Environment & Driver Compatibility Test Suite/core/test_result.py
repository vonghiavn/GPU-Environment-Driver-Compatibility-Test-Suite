class TestResult:
    def __init__(self, name, passed, details=None, error=None):
        self.name = name
        self.passed = passed
        self.details = details or {}
        self.error = error

    def to_dict(self):
        return {
            "name": self.name,
            "passed": self.passed,
            "details": self.details,
            "error": self.error
        }
