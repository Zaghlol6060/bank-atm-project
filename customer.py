class Customer:
  def __init__(self,name,address,phone_number,email):
    self.name=name
    self.address=address
    self.phone_number=phone_number
    self.email=email
    self.accounts={}



  def __str__(self):
    return f"Customer: {self.name}, Address: {self.address}, Phone: {self.phone_number}, Email: {self.email}, Accounts: {(self.accounts)}"


  def add_account(self,account):
    self.accounts[account.account_number] = account
