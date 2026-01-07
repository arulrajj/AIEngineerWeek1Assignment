import csv

class TestCase:
    def __init__(self, test_id, test_name, module, status="Not Executed"):
        self.test_id = test_id
        self.test_name = test_name
        self.module = module
        self.status = status

    def execute_test(self, result):
        self.status = result

    def display_test_case(self):
        print(f"[{self.test_id}] {self.test_name} | Module: {self.module} | Status: {self.status}")

    def to_csv_row(self):
        return [self.test_id, self.test_name, self.module, self.status, "NA"]

class AutomatedTestCase(TestCase):
    def __init__(self, test_id, test_name, module, automation_tool, status="Not Executed"):
        super().__init__(test_id, test_name, module, status)
        self.automation_tool = automation_tool

    def display_test_case(self):
        print(f"[{self.test_id}] {self.test_name} (Auto: {self.automation_tool}) | Module: {self.module} | Status: {self.status}")

    def to_csv_row(self):
        return [self.test_id, self.test_name, self.module, self.status, self.automation_tool]

class TestSuite:
    def __init__(self, suite_name):
        self.suite_name = suite_name
        self.test_cases = []

    def add_test(self, test_case):
        self.test_cases.append(test_case)

    def run_all_tests(self):
        print(f"\n--- Running Test Suite: {self.suite_name} ---")
        for test in self.test_cases:
            print(f"Executing: {test.test_name}")
            result = input("Enter result (Pass/Fail): ").strip().capitalize()
            while result not in ["Pass", "Fail"]:
                result = input("Invalid input. Enter 'Pass' or 'Fail': ").strip().capitalize()
            test.execute_test(result)

    def save_results_to_csv(self, file_name):
        header = ["Test ID", "Test Name", "Module", "Status", "Automation Tool"]
        try:
            with open(file_name, mode='w', newline='') as file:
                writer = csv.writer(file)
                writer.writerow(header)
                for test in self.test_cases:
                    writer.writerow(test.to_csv_row())
            print(f"\nResults successfully saved to {file_name}")
        except Exception as e:
            print(f"Error saving to CSV: {e}")

    def summary_report(self):
        total = len(self.test_cases)
        passed = sum(1 for t in self.test_cases if t.status == "Pass")
        failed = sum(1 for t in self.test_cases if t.status == "Fail")
        not_executed = sum(1 for t in self.test_cases if t.status == "Not Executed")

        print("\n--- Test Execution Summary ---")
        print(f"Total Tests: {total}")
        print(f"Passed: {passed}")
        print(f"Failed: {failed}")
        print(f"Not Executed: {not_executed}")
        print("------------------------------")

if __name__ == "__main__":
    my_suite = TestSuite("Regression Suite - Jan 2026")

    # Manual Test Cases
    my_suite.add_test(TestCase("TC001", "Verify User Login", "Authentication"))
    my_suite.add_test(TestCase("TC002", "Check Password Reset", "Authentication"))

    # Automated Test Cases
    my_suite.add_test(AutomatedTestCase("TC003", "Cart Add Functionality", "E-Commerce", "Selenium"))
    my_suite.add_test(AutomatedTestCase("TC004", "API Checkout Validation", "Payments", "Playwright"))

    my_suite.run_all_tests()

    my_suite.save_results_to_csv("test_results.csv")

    my_suite.summary_report()
