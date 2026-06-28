""" 
Workflow of project:
1- Input from user(rock,paper,scissor)
2- Computer choise(computer will choose randomly not conditionally)
3- result print

Cases:
A- Rock
Rock-Rock = tie
Rock-Paper = Paper win
Rock- Scissor = Rock win

B- Paper
Paper-Paper = tie
Paper-Rock = Paper win
Paper-Scissor = Scissor win

C- Scissor
Scisssor-Scissor = tie
Scissor-Paper = Scissor win
Scissor-Rock = Rock win

"""
import random
item_list = ["Rock","Paper","Scissor"]

user_choice = (input("Enter your move = Rock,Paper,Scissor = "))
comp_choice = random.choice(item_list)

print(f"User choice = {user_choice},Computer choice = {comp_choice}")

if user_choice == comp_choice:
    print("Both chooses same: = Match tie")

elif user_choice == "Rock":
    if comp_choice == "Paper":
        print("Paper covers Rock = Computer wins")    
    else:
        print("Rock smashes Scissor = you win ")

elif user_choice == "Paper":
    if comp_choice =="Scissor":
        print("Scissor cut Paper: Computer Win")
    else:
        print("Paper cover Rock : You Win") 
elif user_choice == "Scissor":
    if comp_choice == "Paper":
        print("Scissor cut Paper : You Win")
    else:
        print("Rock smashes Scissor : Computer Win")  




