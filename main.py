
from bank import Bank
from customer import Customer
from account import Account
from card import Card
from atm import AtmInterface
from cardreader import CardReader


def main():
  
  my_bank= Bank("CBI","CBI571")

  customer_1=Customer("abdo zaghlol","El mahala","01227684836","zaghlol@gmail.com")

  customer_2=Customer("hany zaghlol","El mahala","012278784836","hanyol@gmail.com")

  Account_1=Account("58455255524525")
  customer_1.add_account(Account_1)
  my_bank.add_customer(customer_1)
  
  Account_2=Account("58415555524525")
  customer_2.add_account(Account_2)
  my_bank.add_customer(customer_2)

  
  card_2=Card("586548454545465","1111")
  Account_2.linke_card(card_2)
  

  card_1=Card("5865446545565465","8750")
  Account_1.linke_card(card_1)

  atm =AtmInterface(my_bank,"zaghlol99")
  card_reader=CardReader(atm)
  card_reader.insert_card(card_1)
  card_reader.insert_card(card_2)
  
if __name__ == "__main__":
  main()
  