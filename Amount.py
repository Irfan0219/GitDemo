class Bank:
    amount = 0
    def __init__(self,withdraw,deposit):
        self.withdraw = withdraw
        self.deposit = deposit

    def withdraw_amount(self):
        if self.withdraw <= Bank.amount:
            Bank.amount -= self.withdraw
            print(f"Withdrawn amount: {self.withdraw}")
            print(f"Remaining balance: {Bank.amount}")
        else:
            print("Insufficient balance")

    def deposit_amount(self):
        if self.deposit > 0:
            Bank.amount += self.deposit
            print(f"Deposited amount: {self.deposit}")
            print(f"Updated balance: {Bank.amount}")
        else:
            print("Invalid deposit amount")
sbi = Bank(50000, 1000000)
sbi.deposit_amount()
sbi.withdraw_amount()