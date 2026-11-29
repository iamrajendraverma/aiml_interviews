from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_get_customers():
    response = client.get("/customers")

    print(f"Status code: {response.status_code}")
    print(f"Response: {response.json()}")

    assert response.status_code == 200

def test_get_customer():
    response  = client.get("/customers/1")
    assert response.status_code == 200
    assert response.json()["name"] == "Raj"

def test_get_customer_active(): 
    response = client.get("/customers/active")
    assert response.status_code ==200
    data  = response.json()
   
    assert len(data) ==3 
def test_post_customer():
    customer = {
        "id": 1,
        "name": "Rajendra",
        "city": "Indore",
        "active": True,
        "age": 45,
        "email": "rajendrarajaramv@gmail.com",
    }
    response = client.post("/customers", json=customer)

    assert response.status_code == 200
    assert response.json()["customer"]["name"] == "Rajendra"





