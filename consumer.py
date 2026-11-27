import requests

BASE_URL = "http://127.0.0.1:6767/api"
summary = []

# 1. GET all orders
r1 = requests.get(f"{BASE_URL}/orders")
print("GET /orders:", r1.status_code, r1.json())
summary.append(f"GET /orders -> {r1.status_code}")

# 2. GET one order
r2 = requests.get(f"{BASE_URL}/orders/1")
print("GET /orders/1:", r2.status_code, r2.json())
summary.append(f"GET /orders/1 -> {r2.status_code}")

# 3. POST create new order
new_order = {
    "student_name": "Mark",
    "items": ["Fries", "Milk Tea"],
    "total_price": 100
}
r3 = requests.post(f"{BASE_URL}/orders", json=new_order)
print("POST /orders:", r3.status_code, r3.json())
summary.append(f"POST /orders -> {r3.status_code}")

# 4. PATCH update order status
r4 = requests.patch(f"{BASE_URL}/orders/2", json={"status": "Preparing"})
print("PATCH /orders/2:", r4.status_code, r4.json())
summary.append(f"PATCH /orders/2 -> {r4.status_code}")

# 5. Error handling (404 Not Found & 400 Bad Request)
r_404 = requests.get(f"{BASE_URL}/orders/9999")
if r_404.status_code == 404:
    print("404 Error Handled:", r_404.json())
summary.append(f"GET /orders/9999 (404 Error) -> {r_404.status_code}")

r_400 = requests.post(f"{BASE_URL}/orders", json={})
if r_400.status_code == 400:
    print("400 Error Handled:", r_400.json())
summary.append(f"POST /orders (400 Error) -> {r_400.status_code}")

# 6. DELETE the created order
r5 = requests.delete(f"{BASE_URL}/orders/2")
print("DELETE /orders/2:", r5.status_code, r5.json())
summary.append(f"DELETE /orders/2 -> {r5.status_code}")

# Summary Report
print("\n--- SUMMARY REPORT ---")
for line in summary:
    print(line)
