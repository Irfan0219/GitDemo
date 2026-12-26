class Bank:
    amount = 0
    def __init__(self,withdraw):
        self.withdraw = withdraw
    def withdraw_amount(self):
        if self.withdraw <= Bank.amount:
            Bank.amount -= self.withdraw
            print(f"Withdrawn amount: {self.withdraw}")
            print(f"Remaining balance: {Bank.amount}")
        else:
            print("Insufficient balance")

sbi = Bank(50000, 1000000)
sbi.withdraw_amount()