import getpass

class Keypad:
  def get_securt_input(self,message):
    return getpass.getpass(message)
    
  def get_input(self,message,secure=False):
    if secure:
      return self.get_securt_input(message)
    return input(message)