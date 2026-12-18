import random

def computers_choice():
    options = ["rock" , "paper", "scissors"]
    random_index = random.randint(0,2)
    return options[random_index]

def who_wins(user,computer):
    if user == computer:
        return "It's a tie!"
    
    if (user == "rock" and computer == "scissors") or \
       (user == "scissors" and computer == "paper") or \
       (user == "paper" and computer == "rock"):
        return "You Win!"

    return "Computer Win!"

def game():
    print("Let's play rock paper scissors!")
    user = input("Enter Your Choice: ").lower()

    if user not in ["rock", "paper", "scissors"]:
        print("Invalid Choice")
        return
     
    computer = computers_choice()
    print("Computer Chose:", computer)

    result = who_wins(user, computer)
    print(result)


if __name__ == "__main__":
    game()

               
