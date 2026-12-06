from db import database

def account_gen():
    if len(database) == 0:
        return 101
    return max(database) + 1

def user_reg(name, balance):
   database[account_gen()] = {'name':name, 'balance':balance}
   return database

def current_balance(acc):
    if acc in database:
        print(f"Current balance for {database[acc]['name']} : {database[acc]['balance']}")
    else:
        return "Account not found"