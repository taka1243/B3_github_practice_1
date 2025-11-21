import random
hand = ["rock", "paper", "scissors"]
computerhand = random.choice(hand)
Myhand = random.choice(hand)
if Myhand == computerhand:
    print("It's a tie! Both chose", Myhand)
elif (Myhand == "rock" and computerhand == "scissors") or \
    (Myhand == "paper" and computerhand == "rock") or \
    (Myhand == "scissors" and computerhand == "paper"):
    print("You win! You chose", Myhand, "and the computer chose", computerhand)
else:
    print("You lose! You chose", Myhand, "and the computer chose", computerhand)

