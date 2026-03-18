# fun-003-data-structures Assessment Skeleton
# Students: Implement the functions below based on the README.md requirements

def student_registry(names: list, grades: list) -> dict:
    """
    A university in Grahamstown needs to merge two separate lists into a single student record.
    Goal: Write a function that takes a list of names and a list of integers, returning a dictionary where the name is the key and the grade is the value.
    """
    ok = dict(zip(names, grades))
    return ok

# print(student_registry(names=["Kofi", "Abeba"], grades=[88, 92]))

def unique_visitor_count(logins: list) -> int:
    """
    A tech hub in Nairobi tracks user logins. The list contains many duplicate usernames because people log in multiple times.
    Goal: Use a Set to find the total number of unique individuals who logged in.
    """
    well = {i for i in logins}
    return len(well)

# print(unique_visitor_count(["user1", "user2", "user1", "user3", "user2"]))

def salary_formatter(employees: list) -> list:
    """
    A payroll company in Sandton needs to generate professional salary slips. You are given a list of dictionaries: {"name": str, "salary": float}.
    Goal: Return a list of strings formatted as: "Name: [15 spaces left-aligned] | Salary: R[10 spaces right-aligned with 2 decimals]".
    """
    well = [f'Name: {i.get("name"):<15} | Salary: R{round(i['salary'], 2):>10.2f}' for i in employees]
    # for i in employees:
    #     well.append(f'Name: {i.get("name"):<15} | Salary: R{round(i['salary'], 2):>10.2f}')
    return well
print(salary_formatter([{"name": "Sipho", "salary": 15000.5}]))

def department_spend(transactions: list) -> dict:
    """
    A retail chain wants to know how much each department is spending. You have a list of "Transaction" dictionaries: {"dept": "HR", "amount": 500}.
    Goal: Write a function that iterates through the list and accumulates the totals for each department into a single dictionary.
    """
    ok = {}

    for i in transactions:
        department = i['dept']
        amount = i['amt']

        if department not in ok:
            ok[department] = amount
        
        elif department in ok:
            ok[department] += amount

    return ok

# print(department_spend([{"dept": "IT", "amt": 100}, {"dept": "HR", "amt": 50}, {"dept": "IT", "amt": 200}]))

def recursive_countdown(n: int) -> list:
    """
    Goal: Write a recursive function that takes an integer n and returns a list from n down to 0.
    Constraint: You cannot use range() or a for/while loop. You must use recursion.
    """
    
    if n <= 0:
        return [0]
    else:
        return [n] + recursive_countdown(n - 1)

print(recursive_countdown(3))


def deep_search(data: dict, target_key: str) -> bool:
    """
    A logistics company has a nested "Shipping Container" dictionary. Some dictionaries are inside other dictionaries (nested levels).
    Goal: Write a recursive function that searches through all levels of the dictionary to see if a specific target_key exists anywhere.
    """
    if target_key in data:
        return True
    
    for key, value in data.items():
        if isinstance(value, dict):
            found = deep_search(value, target_key)
            if found:
                return True

    return False
#HHi