# import random
#
# random_integer = random.randint(1, 10)
# print(random_integer)
#
# # Generates a random float between 0.0 and 1.0
# random_float = random.random()
# print(random_float)
# state_of_America=["Califonia","MAryland","Carolina"]
# state_of_America[2]="Califonia"
# state_of_America.append("Shavii Land")
# print(state_of_America)
# fruits=["Mango","Apple","Orange","Pineapple"]
# vegetables=["potato","Tomato"]
# mix=[fruits,vegetables]
# print(mix)
#
#
#
#
#
#
import random

username = input("Type 0 for Paper, 1 for Scissors, 2 for Stone: \n")
computer_choice = random.randint(0, 2)

print(f"Computer chose: {computer_choice}")

if username == str(computer_choice):
    print("It's a draw!")
elif username == "0":
    if computer_choice == 1:
        print("You Lose!")
    else:
        print("You Win!")
elif username == "1":
    if computer_choice == 2:
        print("You Lose!")
    else:
        print("You Win!")
elif username == "2":
    if computer_choice == 0:
        print("You Lose!")
    else:
        print("You Win!")
else:
    print("Invalid input! Please type 0, 1, or 2.")
    print("Invalid input! Please type 0, 1, or 2.")
