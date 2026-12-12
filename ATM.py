import calc as ca
USER_DIC= {
    "name":"Sudarshan",
    "pin": 1234,
    "acc.no":54321,
    "balance":150000
}
def user_info():
    if USER_DIC and USER_DIC("acc.no"):
        return f'''
        Account number : {USER_DIC["acc.co"]},
        Account holder name : {USER_DIC["name"]},
        Account balance : {USER_DIC["balance"]}\n
        '''
    else:
        return "User information is not available.....!"

def check_balance():
    return USER_DIC["balance"]
def withdraw(amount, total_account = USER_DIC["balance"]):
    total_account= ca.withdraw(amount,total_account)
    if total_account is not False:
        USER_DIC["balance"]=total_account
        return f'Amount has been withdrawn sucessfully, your otal balce is:{total_account}'
    else:
        return"Insufficient balance , please check your balance....!"
def deposit(amount, total_amount= USER_DIC["balance"]):
    total_amount= ca.deposit(amount, total_amount)
    USER_DIC["balance"]= total_amount
    return total_amount
def main():
    print("-------Welcome to the ATM--------")
    print("-"*30)
    print()
    print("Please insert your card....!")
    card_config = int(input("Please insert your card (press 1 to insert card)"))
    if card_config==1:
        print("Card has been insertrf Sucessfully......!")
        pin=int(input("Enter your pin"))
        if pin == USER_DIC["pin"]:
            print("Welcome Mr. ", USER_DIC["name"])
            print("your Account infos...\n")
            a=input("Please select the option:\n1.Deposit\n2.Balance\n3.Withdraw")
            match a:
                case "1":
                    d_amount = int(input("Enter the amount to deposit"))
                    print("Amount has been deposited sucessfully, your total Balance is:",deposit(d_amount))
                case "2":
                    print("Your total balacne is:",check_balance())
                case "3":
                    w_amount= int(input("Enter the amount to withdraw:"))
                    print(withdraw(w_amount))
            print("Thank you for using our ATM, Have a nice day...!")
        else:
            print("Invalid pin, please try again...!")
    else:
        print("Please insert valid card....!")
if __name__=="__main__":
    main()

    from time import sleep

def call_lift():
 while True:
   user_request = int(input("Enter your floor (1 to 10): "))

   if user_request < 1 or user_request > 10:
    print("Kindly enter a valid floor")
   else:
    print(f"You are on floor {user_request}")
   return user_request

def move_lift(current_lift, user_request):
 while current_lift != user_request:

  if user_request > current_lift:
   current_lift += 1

  elif user_request < current_lift:
   current_lift -= 1

 sleep(1)
 print("Lift at floor:", current_lift)

 return current_lift

def open_door():
 print("Lift arrived")
 sleep(1)
 print("Door opening")
 sleep(1)
 print("Door closing")

def select_floor():
 while True:
  destination = int(input("Enter destination floor: "))

 if 1 <= destination <= 10:
  print(f"Destination floor: {destination}")
  return destination
 else:
  print("Kindly enter a valid floor (1 to 10)")

def main():
 current_lift = 0

 user_request = call_lift()

 current_lift = move_lift(current_lift, user_request)
 open_door()

 destination = select_floor()

 current_lift = move_lift(current_lift, destination)
 open_door()

if __name__ == "__main__":
 main()


