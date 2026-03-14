# README: `fun-003-data-structures`
## Assessment Structure
### Questions 1–2: Data Structures (Dictionaries & Sets)

### Questions 3–4: Data Manipulation & Formatting

### Questions 5–6: Recursion (The "Hard" logic)

#### Question 1 - `student_registry(names: list, grades: list) -> dict`

A university in Grahamstown needs to merge two separate lists into a single student record.
Goal: Write a function that takes a list of names and a list of integers, returning a dictionary where the name is the key and the grade is the value. 

**Input:**
```python
names=["Kofi", "Abeba"], grades=[88, 92]
```

**Output:**
```python
{"Kofi": 88, "Abeba": 92}
```

#### Question 2 - unique_visitor_count(logins: list) -> int
A tech hub in Nairobi tracks user logins. The list contains many duplicate usernames because people log in multiple times.
Goal: Use a Set to find the total number of unique individuals who logged in.

**Input:**
```python
["user1", "user2", "user1", "user3", "user2"]
```

**Output:**
```python
3
```

#### Question 3 - salary_formatter(employees: list) -> list
A payroll company in Sandton needs to generate professional salary slips. You are given a list of dictionaries: {"name": str, "salary": float}.
Goal: Return a list of strings formatted as: "Name: [15 spaces left-aligned] | Salary: R[10 spaces right-aligned with 2 decimals]".

**Input:**
```python
[{"name": "Sipho", "salary": 15000.5}]
```

**Output:**
```python
["Name: Sipho           | Salary: R  15000.50"]
```

#### Question 4 - department_spend(transactions: list) -> dict
A retail chain wants to know how much each department is spending. You have a list of "Transaction" dictionaries: {"dept": "HR", "amount": 500}.
Goal: Write a function that iterates through the list and accumulates the totals for each department into a single dictionary.

**Input:**
```python
[{"dept": "IT", "amt": 100}, {"dept": "HR", "amt": 50}, {"dept": "IT", "amt": 200}]
```

**Output:**
```python
{"IT": 300, "HR": 50}
```

#### Question 5 - recursive_countdown(n: int) -> list
Goal: Write a recursive function that takes an integer n and returns a list from n down to 0.

Constraint: You cannot use range() or a for/while loop. You must use recursion.

**Input:**
```python
3
```

**Output:**
```python
[3, 2, 1, 0]
```

#### Question 6 - deep_search(data: dict, target_key: str) -> bool
A logistics company has a nested "Shipping Container" dictionary. Some dictionaries are inside other dictionaries (nested levels).
Goal: Write a recursive function that searches through all levels of the dictionary to see if a specific target_key exists anywhere.

**Input:**
```python
data={"A": {"B": {"C": "Found"}}}, target_key="C"
```

**Output:**
```python
True
```