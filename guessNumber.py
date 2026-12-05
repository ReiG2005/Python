import random
import time

points = 0

def main():
    print("=======Welcome to guess the number game!=======\n")
    print("Choose how many number you want to include in")
    time.sleep(2)
    print("(1) 50 numbers")
    print("(2) 100 numbers")
    print("(3) 150 numbers")
    print("(4) 200 numbers")
    print("(5) Exit The Game")
    user = int(input())
    if user == 1:
        option50()
    elif user == 2:
        option100()
    elif user == 3:
        option150()
    elif user == 4:
        option200()
    else:
        print("Thank you for using the app!")

def option50():
    global points
    random_num = random.randint(1,50)
    time.sleep(2)
    print("Guess the number that has been choosed: ")
    user = int(input())
    time.sleep(2)
    print("Your answer is: ")
    time.sleep(2)
    if user == random_num:
        print(f"Correct! The number was {random_num}\n")
        points += 10
        print(f"\nYou have {points} points")
    else:
        print(f"Wrong! The number was {random_num}")
        print(f"You have {points} points\n")
    print("Do you still want to continue?")
    
    user = str(input())
    if user == "y":
        option50()
    elif user == "n":
        main()

def option100():
    global points
    random_num = random.randint(1,100)
    time.sleep(2)
    print("Guess the number that has been choosed: ")
    user = int(input())
    time.sleep(2)
    print("Your answer is: ")
    time.sleep(2)
    if user == random_num:
        print(f"Correct! The number was {random_num}\n")
        points += 25
        print(f"\nYou have {points} points")
    else:
        print(f"Wrong! The number was {random_num}")
        print(f"You have {points} points\n")
    print("Do you still want to continue?")
    
    user = str(input())
    if user == "y":
        option100()
    elif user == "n":
        main()

def option150():
    global points
    random_num = random.randint(1,150)
    time.sleep(2)
    print("Guess the number that has been choosed: ")
    user = int(input())
    time.sleep(2)
    print("Your answer is: ")
    time.sleep(2)
    if user == random_num:
        print(f"Correct! The number was {random_num}\n")
        points += 50
        print(f"\nYou have {points} points")
    else:
        print(f"Wrong! The number was {random_num}")
        print(f"You have {points} points\n")
    print("Do you still want to continue?")
    
    user = str(input())
    if user == "y":
        option150()
    elif user == "n":
        main()

def option200():
    global points
    random_num = random.randint(1,200)
    time.sleep(2)
    print("Guess the number that has been choosed: ")
    user = int(input())
    time.sleep(2)
    print("Your answer is: ")
    time.sleep(2)
    if user == random_num:
        print(f"Correct! The number was {random_num}\n")
        points += 100
        print(f"\nYou have {points} points")
    else:
        print(f"Wrong! The number was {random_num}")
        print(f"You have {points} points\n")
    print("Do you still want to continue?")
    
    user = str(input())
    if user == "y":
        option200()
    elif user == "n":
        main()
main()
