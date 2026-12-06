
customers = {'1005': {}}

'''
if acc_no not exists create a new one and push them to customers
allow new customer to deposit cash and show balance

'''
def create_customers(data:dict, acc_num:int, name:str, balance:int)->dict:
        
    if acc_num not in data:
        data.update({acc_num: {'name':name, 'balance':balance}})
    return data

def cash_deposit(data:dict, deposit:int) -> str:
    balance = data['balance']
    if acc_num in data:
        balance+= deposit
    return f'amount {deposit} successfully added to your account {acc_num}. Your current balance is {balance}'

print(globals())
acc_num = int(input('Enter the account number'))
cus_name = input('Enter your name')
new_cusmtomers = create_customers(customers, acc_num=acc_num, name=cus_name, balance=0)
cash_deposit(customers)
# print(new_cusmtomers.keys())

# print(globals())

# loyalty_records=()
# loyalty_records

import boto3
boto3
print(globals())
