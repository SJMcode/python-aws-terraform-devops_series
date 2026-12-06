class Bank:
    bank_name = 'Federal Bank'
    head_office = 'Kozhikode'
    year_of_foundation = 1978

    def __init__(self, bank_manager, ifsc_code):
        self.bank_manager = bank_manager
        self.ifsc_code = ifsc_code

    @classmethod
    def change_branch(cls, new_branch):
        cls.head_office = new_branch

    def bank_details(self):
        print(f"{self.bank_manager} , {self.ifsc_code}, {self.bank_name}")


calicut = Bank('Ramraj', 'FDRL0001')
calicut.bank_details()