import random
import time

goal_count_user = 0
goal_count_cpu = 0
directions = ["l", "m", "r"]            # l is for left, m is for middle and r is for right

def player_shooting():
    time.sleep(1)
    global goal_count_user
    print("You are the Player to shoot")
    time.sleep(1)
    print("Choose where to shoot penalty: ")
    user = str(input())
    cpu= random.choice(directions)
    print("Now its time to shoot")
    time.sleep(1)
    print("Player starting to run")
    time.sleep(1)
    print("He shoots...")
    time.sleep(1)
    if user != cpu:
        print("User scored the penalty")
        goal_count_user += 1
    else:
        print("Cpu save the penalty")
            
def player_defending():
    global goal_count_cpu
    time.sleep(1)
    print("You are the Goalkeeper")
    time.sleep(1)
    print("Choose which direction to save the penalty: ")
    user = str(input())
    cpu = random.choice(directions)
    print("Now its time to shoot")
    time.sleep(1)
    print("Player starting to run")
    time.sleep(1)
    print("He shoots...")
    time.sleep(1)
    if user != cpu:
        print("Cpu scores the penalty")
        goal_count_cpu += 1
    else:
        print("User save the penalty")
        
for penalty in range (1,6):
    player_shooting()
    player_defending()
if goal_count_user > goal_count_cpu:
    print("Congratulations! You won the Champions League!")
elif goal_count_cpu == goal_count_user:
    print("Match is draw")
else:
    print("Game over! Cpu won the game!")
print(f"User {goal_count_user} - {goal_count_cpu} Cpu")
