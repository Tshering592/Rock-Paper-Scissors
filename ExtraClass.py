import random  

list = ["Scissors", "Paper", "Rock"]

user_input = input("Scissors, Paper, Rock: ").capitalize()

if user_input in list:
    print(f"You chose: {user_input}")
    
    computer_choice = random.choice(list)
    print(f"Computer chose: {computer_choice}")
    
    if user_input == computer_choice:
        print("It's a tie!😒😒")
        
    elif (user_input == "Scissors" and computer_choice == "Paper"):
        print("You win! 😁😊")
        
    elif (user_input == "Paper" and computer_choice == "Rock"):
        print("You win! 😁😊")
        
    elif (user_input == "Rock" and computer_choice == "Scissors"):
        print("You win! 😁😊")
        
    else:
        print("You Lose!😢😭")

else:
    print("Invalid choice. Please choose Scissors, Paper, or Rock.")