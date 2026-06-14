print(" Welcome to DecodeBot")
print("Type 'help' to see commands")
print("Type 'bye' to exit")

while True:

    user = input("You: ").lower()

    if user in ["hello", "hi", "hey"]:
        print("Bot: Hello! Nice to meet you.")

    elif user == "how are you":
        print("Bot: I am fine. Thanks for asking!")

    elif user == "your name":
        print("Bot: My name is DecodeBot.")

    elif user == "who created you":
        print("Bot: I was created using Python and if-else logic.")

    elif user == "help":
        print("""
Commands:
hello
hi
hey
how are you
your name
who created you
bye
""")

    elif user == "bye":
        print("Bot: Goodbye!")
        break

    else:
        print("Bot: Sorry, I don't understand.")