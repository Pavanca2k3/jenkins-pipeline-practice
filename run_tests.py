import unittest
import xml.etree.ElementTree as ET
import os
import sys
import time
import traceback

import test_calculator


class RecordingResult(unittest.TestResult):
    def __init__(self):
        super().__init__()
        self.cases = []

    def startTest(self, test):
        super().startTest(test)
        self.started = time.monotonic()

    def addSuccess(self, test):
        super().addSuccess(test)
        self.cases.append((test, "passed", "", time.monotonic() - self.started))

    def addFailure(self, test, err):
        super().addFailure(test, err)
        self.cases.append((
            test, "failure",
            "".join(traceback.format_exception(*err)),
            time.monotonic() - self.started
        ))

    def addError(self, test, err):
        super().addError(test, err)
        self.cases.append((
            test, "error",
            "".join(traceback.format_exception(*err)),
            time.monotonic() - self.started
        ))

    def addSkip(self, test, reason):
        super().addSkip(test, reason)
        self.cases.append((test, "skipped", reason, time.monotonic() - self.started))


suite = unittest.defaultTestLoader.loadTestsFromModule(test_calculator)
result = RecordingResult()
suite.run(result)

root = ET.Element(
    "testsuite",
    name="CalculatorTests",
    tests=str(result.testsRun),
    failures=str(len(result.failures)),
    errors=str(len(result.errors)),
    skipped=str(len(result.skipped))
)

for test, status, message, duration in result.cases:
    case = ET.SubElement(
        root,
        "testcase",
        classname=test.__class__.__name__,
        name=test._testMethodName,
        time=f"{duration:.3f}"
    )

    if status != "passed":
        ET.SubElement(case, status, message=message).text = message

os.makedirs("reports", exist_ok=True)
ET.ElementTree(root).write(
    "reports/junit-results.xml",
    encoding="utf-8",
    xml_declaration=True
)

print(f"Tests executed: {result.testsRun}")
print(f"Failures: {len(result.failures)}")
print(f"Errors: {len(result.errors)}")
print(f"Skipped: {len(result.skipped)}")

sys.exit(0 if result.wasSuccessful() else 1)
