import random
computer_no=random.randint(1,10)

def sameno(target,number):
    if target==number:
        result="win"
    elif target>number:
        result="guess higher"
    else:
        result="guess lower"

    return result
print("Guess a number")

guess=int(input("What is your guess: "))   #user input

high_or_low=sameno(computer_no,guess)

while high_or_low !="win":
    if high_or_low =="guess higher":
        guess=int(input("too low, try again! "))
    else:
        guess=int(input("too high, try again! "))

    high_or_low=sameno(computer_no,guess)
input("exit")