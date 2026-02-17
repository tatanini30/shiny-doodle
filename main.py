print("Hi! I am your chatbox. Type 'bye' to exit.  ")
while True:
    user = input("You: ").lower()
    if "hello" in user or "hi" in user:
        print("Bot: Hello bello!")
    elif "how are you" in user:
        print("Bot: Nothing much, wbu?")
    elif "bye" in user:
        print("Bot:byeeeeeeeeeeeeeeeeeeeee")
        break
    else:
        print("Bot: soli la, i tak fhm")