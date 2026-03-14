import pytest
from fun_003_data_structures import (
    student_registry,
    unique_visitor_count,
    salary_formatter,
    department_spend,
    recursive_countdown,
    deep_search
)

# Test student_registry
class TestStudentRegistry:
    def test_basic_case(self):
        names = ["Kofi", "Abeba"]
        grades = [88, 92]
        expected = {"Kofi": 88, "Abeba": 92}
        assert student_registry(names, grades) == expected

    def test_empty_lists(self):
        names = []
        grades = []
        expected = {}
        assert student_registry(names, grades) == expected

    def test_single_student(self):
        names = ["Alice"]
        grades = [95]
        expected = {"Alice": 95}
        assert student_registry(names, grades) == expected

    def test_multiple_students(self):
        names = ["A", "B", "C", "D"]
        grades = [80, 85, 90, 95]
        expected = {"A": 80, "B": 85, "C": 90, "D": 95}
        assert student_registry(names, grades) == expected

    def test_duplicate_names(self):
        names = ["John", "John", "Jane"]
        grades = [70, 75, 80]
        # Assuming last grade wins or first, but since dict, last
        expected = {"John": 75, "Jane": 80}
        assert student_registry(names, grades) == expected

# Test unique_visitor_count
class TestUniqueVisitorCount:
    def test_basic_case(self):
        logins = ["user1", "user2", "user1", "user3", "user2"]
        expected = 3
        assert unique_visitor_count(logins) == expected

    def test_all_unique(self):
        logins = ["a", "b", "c", "d"]
        expected = 4
        assert unique_visitor_count(logins) == expected

    def test_all_same(self):
        logins = ["x", "x", "x", "x"]
        expected = 1
        assert unique_visitor_count(logins) == expected

    def test_empty_list(self):
        logins = []
        expected = 0
        assert unique_visitor_count(logins) == expected

    def test_single_login(self):
        logins = ["user1"]
        expected = 1
        assert unique_visitor_count(logins) == expected

    def test_mixed_types(self):
        # Assuming list can have mixed types, but probably strings
        logins = ["user1", 123, "user1", 123]
        expected = 2
        assert unique_visitor_count(logins) == expected

# Test salary_formatter
class TestSalaryFormatter:
    def test_basic_case(self):
        employees = [{"name": "Sipho", "salary": 15000.5}]
        expected = ["Name: Sipho           | Salary: R  15000.50"]
        assert salary_formatter(employees) == expected

    def test_multiple_employees(self):
        employees = [
            {"name": "Alice", "salary": 20000.0},
            {"name": "Bob", "salary": 25000.75}
        ]
        expected = [
            "Name: Alice           | Salary: R  20000.00",
            "Name: Bob             | Salary: R  25000.75"
        ]
        assert salary_formatter(employees) == expected

    def test_zero_salary(self):
        employees = [{"name": "Zero", "salary": 0.0}]
        expected = ["Name: Zero            | Salary: R      0.00"]
        assert salary_formatter(employees) == expected

    def test_long_name(self):
        employees = [{"name": "VeryLongNameHere", "salary": 1000.0}]
        expected = ["Name: VeryLongNameHere | Salary: R   1000.00"]
        assert salary_formatter(employees) == expected

    def test_high_salary(self):
        employees = [{"name": "Rich", "salary": 999999.99}]
        expected = ["Name: Rich            | Salary: R 999999.99"]
        assert salary_formatter(employees) == expected

    def test_empty_list(self):
        employees = []
        expected = []
        assert salary_formatter(employees) == expected

# Test department_spend
class TestDepartmentSpend:
    def test_basic_case(self):
        transactions = [
            {"dept": "IT", "amt": 100},
            {"dept": "HR", "amt": 50},
            {"dept": "IT", "amt": 200}
        ]
        expected = {"IT": 300, "HR": 50}
        assert department_spend(transactions) == expected

    def test_single_transaction(self):
        transactions = [{"dept": "Finance", "amt": 500}]
        expected = {"Finance": 500}
        assert department_spend(transactions) == expected

    def test_empty_list(self):
        transactions = []
        expected = {}
        assert department_spend(transactions) == expected

    def test_multiple_depts(self):
        transactions = [
            {"dept": "A", "amt": 10},
            {"dept": "B", "amt": 20},
            {"dept": "A", "amt": 30},
            {"dept": "C", "amt": 40}
        ]
        expected = {"A": 40, "B": 20, "C": 40}
        assert department_spend(transactions) == expected

    def test_zero_amounts(self):
        transactions = [
            {"dept": "IT", "amt": 0},
            {"dept": "HR", "amt": 0}
        ]
        expected = {"IT": 0, "HR": 0}
        assert department_spend(transactions) == expected

# Test recursive_countdown
class TestRecursiveCountdown:
    def test_basic_case(self):
        n = 3
        expected = [3, 2, 1, 0]
        assert recursive_countdown(n) == expected

    def test_zero(self):
        n = 0
        expected = [0]
        assert recursive_countdown(n) == expected

    def test_one(self):
        n = 1
        expected = [1, 0]
        assert recursive_countdown(n) == expected

    def test_five(self):
        n = 5
        expected = [5, 4, 3, 2, 1, 0]
        assert recursive_countdown(n) == expected

    def test_large_number(self):
        n = 10
        expected = list(range(10, -1, -1))
        assert recursive_countdown(n) == expected

# Test deep_search
class TestDeepSearch:
    def test_basic_case(self):
        data = {"A": {"B": {"C": "Found"}}}
        target_key = "C"
        expected = True
        assert deep_search(data, target_key) == expected

    def test_key_not_found(self):
        data = {"A": {"B": {"C": "Found"}}}
        target_key = "D"
        expected = False
        assert deep_search(data, target_key) == expected

    def test_key_at_top_level(self):
        data = {"A": 1, "B": {"C": 2}}
        target_key = "A"
        expected = True
        assert deep_search(data, target_key) == expected

    def test_empty_dict(self):
        data = {}
        target_key = "any"
        expected = False
        assert deep_search(data, target_key) == expected

    def test_deeply_nested(self):
        data = {"level1": {"level2": {"level3": {"level4": "value"}}}}
        target_key = "level4"
        expected = True
        assert deep_search(data, target_key) == expected

    def test_multiple_keys(self):
        data = {"A": {"B": "val"}, "C": {"D": "val2"}}
        target_key = "D"
        expected = True
        assert deep_search(data, target_key) == expected

    def test_key_in_list(self):
        # Assuming dict values can be lists, but probably not searching lists
        data = {"A": [1, 2, {"B": "val"}]}
        target_key = "B"
        # Depending on implementation, may or may not search inside lists
        # For now, assume it only searches dicts
        expected = False  # if not searching lists
        assert deep_search(data, target_key) == expected