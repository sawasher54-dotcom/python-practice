
print("==========================")
print("      MIRROR AI")
print("==========================")

name = input("What is your name? ")

print("Hello", name)
print("How can I help you?")

while True:

    question = input("You: ").lower()

    if question == "hello":
        print("MIRROR: Hello! Welcome back.")

    elif question == "how are you":
        print("MIRROR: I am fine. Thank you!")

    elif question == "what is your name": 
        print("MIRROR: My name is MIRROR.")
  
    elif question == "who are you":
        print("MIRROR: I am your personal assistant.")

    elif question == "help":
        print("MIRROR: How can I help you today?")

    elif question == "exit":
        print("MIRROR: Goodbye!")
        break

    else:
        print("MIRROR: Sorry, I don't understand.")
