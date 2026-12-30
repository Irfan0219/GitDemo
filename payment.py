import uuid
from abc import ABC, abstractmethod
class amount(ABC):
    def __init__(self):
        self.amount = 1000000
        self._transaction_id = "TXT-" + str(uuid.uuid4())
        self._upi_id = "7396291976@ybl"
        self._netbanking_id = "Net-874321"
        self._upi_payment = "UPI-phonepay"
        self._netbanking_payment = "NET-984639392"
        self.pin = None  # pin number should be only 4 digits
        self.cash_payment = 10000
        self._debit_card_type = "Visa"
        self._credit_card_type = "Mastercard"
        self.wallet_payment = None
        self.debit_card_number = None
        self.credit_card_number = None
    @abstractmethod
    def netbanking(self, amount):
      pass
    def upi(self, amount):
       pass
class PaymentProcessor(amount):
    def __init__(self):
        super().__init__()
        self._debit_card = None
        self._credit_card = None
        self._wallet = None
    def netbanking(self, amount):
        if amount <= 0:
            return "InsufficientFunds"
        self.amount = amount
        self._transaction_id = "TXT-" + str(uuid.uuid4())
        self._netbanking_payment = "NET-984639392"
        return self._netbanking_payment
    def upi(self, amount):
        if amount <= 0:
            return "InsufficientFunds"
        self.amount = amount
        self._transaction_id = "TXT-" + str(uuid.uuid4())
        self._upi_payment = "UPI-phonepay"
        return self._upi_payment
    def debit_card(self, amount):
        if amount <= 0:
            return "InsufficientFunds"
        self.amount = amount
        self.pin = input("Enter your debit card pin: ")
        self._transaction_id = "TXT-" + str(uuid.uuid4())
        self._debit_card = "DEB- SBI Card" #debit card does not have a unique identifier like credit card, so we can use the bank name as the identifier
        self.pin = str(uuid.uuid4())[:4]
        return self._debit_card
    def credit_card(self, amount):
        if amount <= 0:
            return "InsufficientFunds"
        self.amount = amount
        self.pin = input("Enter your credit card pin: ")
        self._transaction_id = "TXT-" + str(uuid.uuid4())
        self._credit_card = "CRED- Mastercard" #credit card has a unique identifier, so we can use the card type as the identifier
        self.pin = str(uuid.uuid4())[:4]
        return self._credit_card
    def cash(self, amount):
        self.amount = amount
        self.cash_payment = "CASH"
        self._transaction_id = "TXT-" + str(uuid.uuid4())
        return self.cash_payment
    def wallet(self, amount):
        self.amount = amount
        self.pin = input("Enter your wallet pin: ")
        self._transaction_id = "TXT-" + str(uuid.uuid4())
        self.wallet_payment = "WAL-Google pay wallet" #wallet payment does not contact any identifier, so we can use the wallet name as the identifier
        return self.wallet_payment
payment = PaymentProcessor()
total_amount = 1000000
print(payment.netbanking(total_amount - 59609))
print(payment.upi(total_amount - 38500))
print(payment.debit_card(total_amount - 45500))
print(payment.credit_card(total_amount - 78100))
print(payment.cash(total_amount - 9000))
print(payment.wallet(total_amount - 1250))



