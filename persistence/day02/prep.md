#### Question 1 – Python for loop with synthetic data
Scenario: You have customer records in a Python list.

```python
customers = [
    {"id": 1, "name": "Raj", "city": "Delhi", "active": True},
    {"id": 2, "name": "Amit", "city": "Mumbai", "active": False},
    {"id": 3, "name": "Alka", "city": "Delhi", "active": True},
    {"id": 4, "name": "John", "city": "Pune", "active": True},
    {"id": 5, "name": "Sara", "city": "Mumbai", "active": False}
]
```

### 1 . Task: Python and FastAPI

[A]Write a Python program using a for loop to:(Basic Python)

- [✅] Look at the `customers` list (5 records with `id`, `name`, `city`, `active`) and confirm what each field holds.
- [✅ ] **Step 1:** Use a `for` loop to print every active customer.
- [ ✅] **Step 2:** Use a counter in the loop to count the active customers, then print the total.
- [✅ ] **Step 3:** Use a `for` loop to print the customers whose city is Delhi.
- [✅ ] **Step 4:** Create an empty list, loop through the customers, and add each inactive customer to it.
- [✅ ] Run the program and check that the printed results match what you expect from the data.

[B] Now let's convert your Python logic into a FastAPI application.

Scenario: You need to expose customer data through REST APIs.

Use the same synthetic customer data.

Requirements:
1. [✅] GET /customers – Return all customers.
2. [✅] GET /customers/active – Return only active customers.
3. [✅]GET /customers/{customer_id} – Return a customer by ID.
4. [✅] POST /customers – Add a new customer.
5. [✅] Return HTTP 404 if the customer doesn't exist.


