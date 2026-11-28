from data import customers
from http_client import active_customers,customers_by_city,inactive_customers,get_customers,customer
from model import Customer

from fastapi import FastAPI,HTTPException

app = FastAPI()


@app.get("/")
def root():
    return {"message": "Hello from aiml-interviews!"}

@app.get("/customers")
def get_cus():
    return get_customers(customers)
    
@app.get("/customers/active")
def get_active_cus():
    return active_customers(customers)

@app.get("/customers/{id}")
def get_customer(id):
    item =customer(customers,id)
    if item: return item
    
    raise HTTPException(
        status_code=404,
        detail="Customer not found"
    )
@app.post("/customers")
def create_customer(customer: Customer):
    new_customer  = {
        "name":customer.name,
        "city":customer.city,
        "active":customer.active
    }
    customers.append(new_customer)
    return  {
        "message": "Customer added successfully",
        "customer": new_customer
    }





def main():
    active_cus =active_customers(customers)
    print(f"Active Customers {active_cus}")
    print(f"Total Active Customer {len(active_cus)}")
    customer_delhi  = customers_by_city(customers,"Delhi")
    print(f"Delhi Customer {customer_delhi}")
    inactive_cus  = inactive_customers(customers)
    print(f"Inactive customer {inactive_cus}")



if __name__ == "__main__":
    main()
