from db import database

def cash_deposit(acc, amount):
    if acc not in database:
        return "Account not exist"
    else:
        database[acc]['balance']+=amount
    return database
