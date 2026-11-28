
def active_customers(data):
    return [customer for customer in data if customer["active"]]

def customers_by_city(data,city):
    return [customer for customer in data if customer["city"]==city]   

def inactive_customers(data):
    return [customer for customer in data if not customer["active"]] 
    