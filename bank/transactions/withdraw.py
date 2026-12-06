from db import database

def cash_withdraw(acc, amount):
    if acc in database:
        if database[acc]['balance'] > amount:
            database[acc]['balance'] -= amount
        else:
            return "Insufficient balance"
    else:
        return "Account not found"