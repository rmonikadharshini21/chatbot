import random

def chatbot():

    greetings = ["Hello!", "Hi there!", "Hey! How can I help you?"]

    goodbyes = ["Goodbye!", "See you later!", "Bye! Take care!"]

    jokes = [
        "Why did the computer go to the doctor? Because it had a virus!",
        "What do you call a fake noodle? An impasta!",
        "Why don't scientists trust atoms? Because they make up everything!"
    ]

    joke_number = 0

    print("Welcome to Simple Chatbot")
    print("Type bye to stop")

    while True:

        user = input("\nYou: ")
        user = user.lower()

        if user == "bye" or user == "quit" or user == "exit":
            print("Chatbot:", random.choice(goodbyes))
            break

        elif user == "hello" or user == "hi" or user == "hey":
            print("Chatbot:", random.choice(greetings))

        elif user == "how are you":
            print("Chatbot: I am doing good. Thanks for asking!")

        elif user == "what is your name":
            print("Chatbot: My name is PyBot")

        elif user == "how old are you":
            print("Chatbot: I am a computer program, so I do not have an age")

        elif user == "weather":
            print("Chatbot: Sorry, I cannot check live weather")

        elif user == "joke" or user == "tell me a joke":
            print("Chatbot:", jokes[joke_number])

            joke_number = joke_number + 1

            if joke_number == len(jokes):
                joke_number = 0

        elif user == "thank you" or user == "thanks":
            print("Chatbot: You are welcome!")

        elif user == "help":
            print("Chatbot: You can talk with me by typing simple messages")

        else:
            print("Chatbot: Sorry, I do not understand")


chatbot()