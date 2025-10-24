
import random

x = random.randint(1, 100)

for i in range(1, 8):
    z = int(input("enter the number: "))
    if z == x:
        print("you guessed right")
        break
    elif z > x:
        print("too high")
    elif z < x:
        print("too low")

print("the number is", x)
