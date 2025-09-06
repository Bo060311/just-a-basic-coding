import random

bad = ["Nah", "Try again, bro"]
num = random.randint(0, 100)
count = 0
print(num)  # Remove or comment this line to hide the answer

running = True

while running:
    try:
        answer = int(input("Choose a number: "))
        count += 1
        if answer < num:
            print("Too low")
        elif answer > num:
            print("Too high")
        else:
            print("Correct")
            running = False
    except ValueError:
        print(random.choice(bad))

print(f"The number is {num}!")
print(f"You answered {count} times.")