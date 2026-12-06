def calling_number(
    number: int, dial: int = 91, *args: tuple, **kwargs: dict[str]
) -> str:
    return (
        f"calling a {number} with {dial}. The gender is {args} and friends are {kwargs}"
    )


print(calling_number(453, 92, "female", f1="saf", f2="jam"))

"""
order:
positional -> number
default
args -> tuple
kwargs -> dictionary when passing -> f1="saf", f2="jam"
"""

my_list = list(range(20))
print(my_list)

num_lt_3 = []
num_gt_2 = []


def my_function() -> dict:
    for num in my_list:
        if num < 3:
            num_lt_3.append(num)
        elif num > 2:
            num_gt_2.append(num)
    return {"num_lt_3": num_lt_3, "num_gt_2": num_gt_2}


print(my_function())


bank_transactions = [
    {
        "txn_id": "TXN1001",
        "usr_id": "USR01",
        "amount": 2500.50,
        "location": "Mumbai",
        "prev_locations": [],
    },
    {
        "txn_id": "TXN1002",
        "usr_id": "USR02",
        "amount": 499.00,
        "location": "Bengaluru",
        "prev_locations": [],
    },
    {
        "txn_id": "TXN1003",
        "usr_id": "USR01",
        "amount": 12000.00,
        "location": "Delhi",
        "prev_locations": ["Mumbai"],
    },
    {
        "txn_id": "TXN1004",
        "usr_id": "USR03",
        "amount": 150.75,
        "location": "Kochi",
        "prev_locations": [],
    },
    {
        "txn_id": "TXN1005",
        "usr_id": "USR04",
        "amount": 8500.00,
        "location": "Chennai",
        "prev_locations": [],
    },
    {
        "txn_id": "TXN1006",
        "usr_id": "USR02",
        "amount": 320.25,
        "location": "Hyderabad",
        "prev_locations": ["Bengaluru"],
    },
    {
        "txn_id": "TXN1007",
        "usr_id": "USR05",
        "amount": 45000.00,
        "location": "Pune",
        "prev_locations": [],
    },
    {
        "txn_id": "TXN1008",
        "usr_id": "USR03",
        "amount": 75.00,
        "location": "Kolkata",
        "prev_locations": ["Kochi"],
    },
    {
        "txn_id": "TXN1009",
        "usr_id": "USR01",
        "amount": 1850.00,
        "location": "Kozhikode",
        "prev_locations": ["Mumbai", "Delhi"],
    },
    {
        "txn_id": "TXN1010",
        "usr_id": "USR04",
        "amount": 640.50,
        "location": "Jaipur",
        "prev_locations": ["Chennai"],
    },
]


# write algorithm
# build application logic using relevant req.
# if repeating -> make a function
# parameterize external factors

# status = flagged if txn_amt > 10000
# locatio not in previous transaction -> status : review required
# if both above condition met > block the user


def txn_amt_flag(data: list[dict], amount: int) -> None:
    for txn in data:
        tx_amount = txn["amount"]
        print(amount)
        if tx_amount > amount:
            txn["status"] = "flagged"
    return "success"


print(txn_amt_flag(bank_transactions, 10000))

"""
Functional Programming Algorithm
Write the Algorithm
Build the logic.
Check if this is a function candidate, define a fucntion just above the logic.
Make the logic part of the function,
Check if any external dependency. If yes, parameterize the external factors into a variable.
Pass the variable as a parameyter into the fucntion & annotate the parameters
Execute the function with arghuments.
Return appropriately
Annotate the return data type
Sample Excercise
bash
Copy
"""
orders = [
    {
        "id": "ORD-101",
        "items": [("Laptop", 1200.00, 1), ("Mouse", 25.50, 2)],
        "vip": True,
        "country": "LV",
    },
    {"id": "ORD-102", "items": [("Monitor", 300.00, 3)], "vip": False, "country": "DE"},
    {
        "id": "ORD-103",
        "items": [("USB Cable", 10.00, 1)],
        "vip": False,
        "country": "LV",
    },
]

print("="*40)
# =  VIP customers get 15% off the subtotal. Non-VIP customers get 5% off only if their subtotal is over 500.
def vip_discount(sales_data: str, vip_discount: float, normal_discount: float = 0.5) -> None:
    for item in sales_data:
        sub_total = item["items"][0][1] * item["items"][0][2]
        print(sub_total)
        if item["vip"]:
            payable_price = sub_total - (sub_total * vip_discount)
            print(f"pay only {payable_price} by {item['id']}")
        elif sub_total > 500:
            payable_price = sub_total - (sub_total * normal_discount)
            print(f"pay only {payable_price} by {item['id']}")


vip_discount(orders, 0.15, 0.05)
vip_discount(orders, 0.20, 0.02)

