while True:
    msg = input("You")

    if "hello" in msg.lower():
        print("Bot: Hi Abhaya")
    elif "how are you" in msg.lower():
        print("Bot: Running from a Local device")
    elif "bye" in msg.lower():
        print("cyaaa")
        break
    else:
        print("Bot: I don't understand")