import random

choices = ["snake", "water", "gun"]

bot = random.choice(choices)
you = input("Enter your choice (snake, water, gun): ")

print("Bot chose:", bot)

if you == bot:
    print("Draw!")
elif (
    (you == "snake" and bot == "water") or \
    (you == "water" and bot == "gun") or \
    (you == "gun" and bot == "snake")
):
    print("You win!")
else:
    print("Bot wins!")