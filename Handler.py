from Transaction import *


class WithdrawHandler:
  def __init__(self,keypad,screen):
    self.keypad = keypad
    self.screen = screen

  def handle(self,account):
    while True:
      amount = self.keypad.get_input('Enter the amount to withdraw: ')
      try:
        amount = float(amount)
        if amount <=0:
          self.screen.show_message("invalid amount, please enter a positive value ")
          continue
        transaction = WithdrawTransaction (amount)
        transaction.execute(account)
        break
      except ValueError:
        self.screen.show_message("Invalid input , Please enter a valid amount: ")

class DepositHandler:
  def __init__(self,keypad,screen):
    self.keypad = keypad
    self.screen = screen

  def handle(self,account):
    while True:
      amount= self.keypad.get_input('Enter the amount to Deposit: ')
      try:
        amount = float(amount)
        if amount <=0:
          self.screen.show_message("invalid amount, please enter a positive value ")
          continue
        transaction = DepositTransaction(amount)
        transaction.execute(account)
        break

      except ValueError:
        self.screen.show_message("Invalid input , Please enter a valid amount: ")

class BalanceInquiryHandler:
  def __init__(self,keypad,screen):
    self.keypad = keypad
    self.screen = screen

  def handle(self,account):
      transaction = BalanceInquiryTransaction()
      transaction.execute(account)


class TransferHandler:
  def __init__(self,keypad,screen,bank):
    self.keypad = keypad
    self.screen = screen
    self.bank=bank

  def handle(self,account):
    while True:
      amount = self.keypad.get_input('Enter the amount : ')
      destination_account_number =self.keypad.get_input('Enter the Reception account:  ')
      
      try:
        amount = float(amount)
        
        if amount <=0:
          self.screen.show_message("invalid amount, please enter a positive value ")
          continue
        transaction = TransferTransaction (amount,destination_account_number,self.bank)
        transaction.execute(account)
        break
      except ValueError:
        self.screen.show_message("Invalid input , Please enter a valid amount: ")
  

class TransactionHistoryHandler:
  def __init__(self,keypad,screen):
    self.keypad = keypad
    self.screen = screen

  def handle(self,account):
     account.display_transaction_history()

class PinChangeHandler:
  
  def __init__(self, keypad, screen):
    self.keypad = keypad
    self.screen = screen

  def handle(self, account):
    while True:
      
      old_pin = self.keypad.get_input("Enter old PIN: ")
      new_pin = self.keypad.get_input("Enter new PIN: ")
      confirm_new_pin = self.keypad.get_input("Confirm new PIN: ")

      if new_pin != confirm_new_pin:

        self.screen.show_message("PINs do not match, please try again.")
        continue  

      changed = account.linked_card.set_pin(old_pin, new_pin)
      if changed:
        self.screen.show_message("PIN changed successfully ✅")
        break   
      else:
        self.screen.show_message("Wrong old PIN ❌")
        break