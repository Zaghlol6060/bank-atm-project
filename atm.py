from kypad import Keypad
from screen import Screen
from Handler import *



class AtmInterface:
  def __init__(self,bank,atm_location):
    self.bank=bank
    self.atm_location=atm_location
    self.keypad=Keypad()
    self.screen=Screen()
    self.withdrow_handler=WithdrawHandler(self.keypad,self.screen)
    self.deposit_handler=DepositHandler(self.keypad,self.screen)
    self.balance_inquiry_handler=BalanceInquiryHandler(self.keypad,self.screen)
    self.pin_change_handler =PinChangeHandler(self.keypad, self.screen)
    self.transaction_history_handler=TransactionHistoryHandler(self.keypad,self.screen)
    self.Transfer_handler= TransferHandler(self.keypad,self.screen,self.bank)

  def display_main_menu(self,account):
    message = """
    1.withdraw
    2.deposit
    3.balance inquiry
    4.view transaction 
    5.Chang PIN
    6.Transfer
    7.EXIT
    choose an option:
    """

    while True:
      choice = self.keypad.get_input(message)
      match choice:
        case "1":
          self.withdrow_handler.handle(account)

        case "2":
          self.deposit_handler.handle(account)

        case "3":
          self.balance_inquiry_handler.handle(account)

        case "4":
          self.transaction_history_handler.handle(account)

        case "5":
          self.pin_change_handler.handle(account)

        case "7":

          ("Ejecting card....\nGoodbye!")
          return
        
        case "6":
          self.Transfer_handler.handle(account)
        case _:
          self.screen.show_message("Invalid choice, please try again.")

      self.keypad.get_input("\npress Enter to continue....")
      self.screen.clear_screen()

