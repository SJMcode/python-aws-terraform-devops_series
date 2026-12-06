from accounts.account import user_reg
from transactions import cash_deposit

print(globals())

safir = user_reg("safir", 1000)
jameel = user_reg("jameel", 1500)
manghat = user_reg("manghat", 2000)
cash_deposit(102, 1012)
# print(current_balance(102))
print(safir)
