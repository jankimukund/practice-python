import random

fruit = ["apple", "banana", "orange", "mango", "grape"]
place = ["delhi", "mumbai", "chennai", "pune", "bangalore"]
adjective = ["big", "small", "red", "green", "yellow"]

guess_letter = []

print("welcome the guessing game")
user_choice = input("Enter your choice, fruit, place or adjective: ").lower()

if user_choice == "fruit":
    choice = random.choice(fruit)
elif user_choice == "place":
    choice = random.choice(place)
elif user_choice == "adjective":
    choice = random.choice(adjective)
else:
    print("invalid choice")
    exit()

attempt = 0

def display(choice, guess):
    global attempt
    attempt += 1

    if choice == guess:
        print("correct guess!")
        return True

    for char in guess:
        if char not in guess_letter:
            guess_letter.append(char)

    hint = ""
    for i in range(len(choice)):
        if choice[i] in guess_letter:
            hint += choice[i] + " "
        else:
            hint += "_ "
    print("Hint: " + hint)

    if all(char in guess_letter for char in choice):
        print("🎉 Congratulations! You guessed all the letters!")
        return True

    return False

while True:
    guess = input("Enter your guess: ").lower()
    if display(choice, guess):
        break

print(f"Game completed in {attempt} attempts!")
