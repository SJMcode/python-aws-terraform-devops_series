external_DB = {}

class Customer:
    def __init__(self, name:str, balance:str):
        self.name = name
        self.balance = balance
    def __str__(self):
        return (f"account details for {self.name} balance {self.balance}")

    def acc_gen(self):
        if len(external_DB)==0:
            return 101
        else:
            return max(external_DB)
    def user_reg(self):
        external_DB[self.acc_gen] = {'user':self.name, 'balance':self.balance}
        return external_DB

safir = Customer('Safir', 1000)
safir_acc = safir.acc_gen()
safir_user = safir.user_reg()
print(safir)
print(safir_acc)
print(safir_user)