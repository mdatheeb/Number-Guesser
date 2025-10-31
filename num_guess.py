from random import randint


def to_check(user_input, random_generated):

    for attempt in range(7):
        user_input = int(input("Enter any number 1-100: "))
        if user_input == random_generated:
            print("Congratulations!")
            break
        elif user_input > random_generated:
            print("Too High")
        elif user_input < random_generated:
            print("Too Low")
    else:
        print(("maximum attempts reached !!"))


print("NUMBER GUESSER")
random_generated = randint(1, 100)
user_input = 0
to_check(user_input, random_generated)
