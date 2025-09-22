import random
n=random.randint(1,100)
a=-1
guesses=1
while (a!=n):
    a=int(input("enter a number:"))
    if (a>n):
        print("Enter lower number please!")
    elif (a<n):
        print("Enter higher number please!")
    guesses+=1
print(f"you have guessed a number {n} in {guesses} guesses")