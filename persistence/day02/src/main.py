from data import customers
from http_client import active_customers,customers_by_city,inactive_customers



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
