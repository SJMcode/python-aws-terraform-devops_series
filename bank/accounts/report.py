from db import database 
def passbook(acc):
    if acc in database:
        print(f"Account details: name:{database[acc]['name']} balance: {database[acc]['balance']}")

