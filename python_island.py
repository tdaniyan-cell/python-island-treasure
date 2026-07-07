print("Welcome to Python Island!")
name = input("What is your name? ")
print(f"Hello, {name}! Welcome aboard!")
age = int(input("How old are you? "))
print(f"Great! You are {age} years old.")
color = input("What is your favorite color? ")
animal = input("What is your favorite animal? ")
pirate_name = f"{color} {animal}"
print(f"Captain {pirate_name}! You are now a pirate of Python Island!")
gold_coins = int(input("How many gold coins do you have? "))
print(f"Awesome, Captain {pirate_name}! You have {gold_coins} gold coins in your treasure chest.")
crew_size = int(input("How many crew members do you have? "))
share_per_member = gold_coins / crew_size
print(f"Each crew member will receive {share_per_member:.2f} gold coins.")
if share_per_member >= 15:
    print("Your crew is happy with their share!")
else:
    print("Your crew is not happy with their share. You might need to find more treasure!")
secret_number = 7
guess = int(input("Guess the secret number between 1 and 10: "))
if guess == secret_number:
    print("Congratulations! You've guessed the secret number and found a hidden treasure!")
else:
    print("Sorry, that's not the secret number. Better luck next time!")
word = input("Enter a word: ")
for i in range(5):
    print(word)
inventory = ["Sword", "Compass", "Map", "Key", "Lantern"]
for item in inventory:
    print(item)
print(f"You have {len(inventory)} items in your inventory.")
cave_age =int(input("How old are you? "))
if cave_age >= 18:
    print("You are old enough to be a pirate!")
else:
    print("You are too young to be a pirate. Come back when you're older!")
gold = int(input("How many gold coins do you have? "))
silver = int(input("How many silver coins do you have? "))
print(f"Total: {gold + silver} coins.")
print(f"Difference: {gold - silver} coins.")
print(f"Product: {gold * silver} coins.")
if silver != 0:
    print(f"Division: {gold / silver:.2f} coins.")
else:
    print("Division: cannot divide by zero!")
print("\n--- TREASURE REPORT ---")
print(f"Captain {pirate_name}'s Treasure Report:")
print(f"age: {age}")
print(f"Gold Coins: {gold_coins}")
print(f"Crew Size: {crew_size}")
print(f"Share per Crew Member: {share_per_member:.2f} gold coins")
print(f"Inventory: {', '.join(inventory)}")
print(f"Total Coins: {gold + silver}")

bonus_number = 12
for attempt in range(1, 4):
    bonus_guess = int(input(f"Attempt {attempt}: Guess the bonus number between 1 and 20: "))
    if bonus_guess == bonus_number:
        print("Congratulations! You've guessed the bonus number and found an extra treasure!")
        break
    else:
        print("Sorry, that's not the bonus number. Try again!")
