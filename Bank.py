Bank_name = "SBI"
Bank_location = "Khammam"
Bank_account_number = "123456789"
Bank_holder_name = "Irfan shaik"
print(f"Bank name",Bank_name)
print(f"Bank location",Bank_location)
print(f"Bank account number",Bank_account_number)
print(f"Bank holder name",Bank_holder_name)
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

    def deposit_amount(self,deposit):
        if deposit > 0:
            Bank.amount += deposit
            print(f"Deposited amount: {deposit}")
            print(f"Updated balance: {Bank.amount}")
        else:
            print("Invalid deposit amount")
    def refund_amount(self,refund):
        if refund > 0:
            Bank.amount += refund
            print(f"Refunded amount: {refund}")
            print(f"Updated balance: {Bank.amount}")
        else:
            print("Invalid refund amount")            



sbi = Bank(50000)
sbi.deposit_amount(1000000)
sbi.withdraw_amount()
sbi.refund_amount(20000)