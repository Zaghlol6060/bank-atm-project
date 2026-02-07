from abc import ABC , abstractmethod
import datetime
from enum import Enum
import uuid


class TransactionType(Enum):
  WITHDRAW = "withdraw"
  DEPOSIT="deposit"
  BALANCE_INQUIRY="Balance Inquiry"
  TRANSFER="transfer"

class Transaction(ABC):   #abstract

  def __init__(self,transaction_type,amount=None):
    self.transaction_id= uuid.uuid4()
    self.timestamp=datetime.datetime.now()
    self.transaction_type =transaction_type
    self.amount=amount

  @abstractmethod
  def execute(self,account):
    ...

class WithdrawTransaction(Transaction):
  def __init__(self,amount):#Constructor
    super().__init__(TransactionType.WITHDRAW,amount)
    self.amount=amount 

  def execute(self, account): 
    if account.balance >= self.amount:
      account.balance -= self.amount
      account.add_transaction(self)
      print(f"withdrawl successful. new balance:{account.balance}")
    else:
      print("insufficent funds")

class DepositTransaction(Transaction):
  def __init__(self,amount):
    super().__init__(TransactionType.DEPOSIT,amount)

  def execute(self, account):
    account.balance += self.amount
    print(f"Deposit successful. new balance:{account.balance}")
    account.add_transaction(self)

class BalanceInquiryTransaction(Transaction):
  def __init__(self):
    super().__init__(TransactionType.BALANCE_INQUIRY,amount=0)

  def execute(self, account):
    self.amount= account.balance
    print(f"BalanceInquiry :{account.balance}")
    account.add_transaction(self)

class TransferTransaction(Transaction):
  def __init__(self,amount,destination_account_number,bank):
    super().__init__(TransactionType.TRANSFER,amount)
    self.amount=amount 
    self.destination_account_number= destination_account_number
    self.bank=bank

  def execute(self, account):
    if account.balance >= self.amount:
      destination_account=self.bank.accounts.get(self.destination_account_number)

      if destination_account:
        account.balance -= self.amount
        destination_account.balance += self.amount
        print(f" Transfer successful. new balance:{account.balance}")
        account.add_transaction(self)
      
      else:
        print("destination account not found ")
      
    else:
      print("insufficent funds")
      
     