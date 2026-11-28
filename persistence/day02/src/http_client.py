
def get_customers(data):
    return data

def active_customers(data):
    return [customer for customer in data if customer["active"]]

def customers_by_city(data,city):
    return [customer for customer in data if customer["city"]==city]   

def inactive_customers(data):
    return [customer for customer in data if not customer["active"]] 

def customer(data,id):
    # the URL gives us a string, but the ids in the data are integers
    return next((c for c in data if c["id"] == int(id)), None)
    