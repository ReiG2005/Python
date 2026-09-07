import time
def options():
    print("(1) Check your balance")
    print("(2) Deposit the money")
    print("(3) Withdraw money")
    print("(4) Exit")
    user_option = int(input())
    if user_option == 1:
        check_balance(balance)
    elif user_option == 2:
        deposit(balance)
    elif user_option == 3:
        withdraw(balance)
    elif user_option == 4:
        print("Thank you for using our bank!")
def check_balance(balance):
    print("Please wait.")
    time.sleep(2)
    print(f"Your balance is {balance}")
    time.sleep(2)
    print("Do you want to choose another option?")
    user_balance = input()
    if user_balance == "y":
        options()
    elif user_balance == "n":
        print("Thank you for using our bank!")
def deposit(balance):
    print("Please wait.")
    time.sleep(2)
    print("How much you want to deposit?")
    user_deposit = int(input())
    print("Please wait.")
    time.sleep(2)
    if user_deposit > 0:
        balance += user_deposit
        print(f"You deposit {user_deposit}€ in your account. Your current balance is {balance}€ ")
        time.sleep(2)
        print("Thank you for using our bank!")
    elif user_deposit < 0:
        print("You didnt deposit any money in your account.")
        time.sleep(2)
        print("Thank you for using our bank!")
def withdraw(balance):
    print("Please wait.")
    time.sleep(2)
    print("How much you want to withdraw:")
    user_withdraw = int(input())
    print("Please wait.")
    time.sleep(2)
    if user_withdraw > 0:
        balance -= user_withdraw
        print(f"You withdraw {user_withdraw}€ from your account. Your current balance is {balance}€")
        time.sleep(2)
        print("Thank you for using our bank!")
    elif user_withdraw < 0:
        print("You didnt input any amount to withdraw.")
        time.sleep(2)
        print("Thank you for using our bank!")
pin_code = 9673
balance = 2000
pin_check = int(input("Enter your PIN: "))
if pin_check == pin_code:
    options()
else:
    print("Your PIN code is incorrect.")
