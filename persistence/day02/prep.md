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

### 2. Pydantic API and Aync programming 

Answer :  Pydantic library is used for data validation like length of name, integer validation,email validation and phone no validation. Aync programming is a async call like Rest API calling multiple api calling. 

```python 
import httpx
from fastapi import FastAPI

app = FastAPI()

@app.get("/external")
async def get_external_data():

    async with httpx.AsyncClient() as client:
        response = await client.get(
            "https://jsonplaceholder.typicode.com/users"
        )

    return response.json()
```
Multiple call in Aync programming 


```python
import asyncio

async def get_customer():
    await asyncio.sleep(2)
    return "Customer data"

async def get_orders():
    await asyncio.sleep(2)
    return "Order data"

async def get_payments():
    await asyncio.sleep(2)
    return "Payment data"

async def main():

    results = await asyncio.gather(
        get_customer(),
        get_orders(),
        get_payments()
    )

    print(results)

asyncio.run(main())
```

Integration of LLM 

```python 

from openai import OpenAI
import os

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

def ask_llm(question: str):

    response = client.chat.completions.create(
        model="gpt-4.1",
        messages=[
            {
                "role": "system",
                "content": "You are a helpful assistant."
            },
            {
                "role": "user",
                "content": question
            }
        ],
        temperature=0.3
    )

    return response.choices[0].message.content
```

What is Langchain and MCP 

Let's take this code with example 

```python 

import os
from dotenv import load_dotenv

from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

# Load environment variables
load_dotenv()

# Initialize LLM
llm = ChatOpenAI(
    model="gpt-4.1-mini",
    temperature=0
)

# Define reusable prompt template
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful customer support assistant."),
    ("human", "{question}")
])

# Connect Prompt + LLM
chain = prompt | llm

# Get user input
question = input("Ask your question: ")

# Execute the chain
response = chain.invoke({
    "question": question
})

# Print LLM response
print("\nAssistant:", response.content)

```