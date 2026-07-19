import random
import datetime

print("=" * 50)
print("      🤖 AI Style Rule-Based Chatbot")
print("Type 'bye' to exit.")
print("=" * 50)

jokes = [
    "Why do programmers love Python? Because it's easy to read!",
    "Why did the computer go to the doctor? Because it caught a virus!",
    "Debugging: Removing the needles from the haystack."
]

quotes = [
    "Believe in yourself.",
    "Success comes from consistency.",
    "Every expert was once a beginner."
]

while True:

    user = input("\nYou : ").lower().strip()

    if user == "bye":
        print("Bot : Goodbye! Have a wonderful day 😊")
        break

    elif any(word in user for word in ["hi", "hello", "hey"]):
        print("Bot : Hello! How can I help you?")

    elif "how are you" in user:
        print("Bot : I'm doing great! Hope you're doing well too.")

    elif "your name" in user:
        print("Bot : I'm a Rule-Based Chatbot written in Python.")

    elif "who created you" in user:
        print("Bot : I was created using Python programming.")

    elif "python" in user:
        print("Bot : Python is an easy and powerful programming language.")

    elif "ai" in user or "artificial intelligence" in user:
        print("Bot : Artificial Intelligence enables computers to perform tasks that normally require human intelligence.")

    elif "machine learning" in user:
        print("Bot : Machine Learning is a branch of AI that learns from data.")

    elif "chatbot" in user:
        print("Bot : A chatbot is software that interacts with users through conversation.")

    elif "date" in user:
        today = datetime.date.today()
        print("Bot :", today.strftime("%d-%m-%Y"))

    elif "time" in user:
        now = datetime.datetime.now()
        print("Bot :", now.strftime("%I:%M:%S %p"))

    elif "joke" in user:
        print("Bot :", random.choice(jokes))

    elif "quote" in user or "motivate" in user:
        print("Bot :", random.choice(quotes))

    elif "thank" in user:
        print("Bot : You're welcome!")

    elif "good morning" in user:
        print("Bot : Good Morning! Have a nice day!")

    elif "good afternoon" in user:
        print("Bot : Good Afternoon!")

    elif "good evening" in user:
        print("Bot : Good Evening!")

    elif "good night" in user:
        print("Bot : Good Night! Sweet dreams!")

    elif "weather" in user:
        print("Bot : Sorry, I cannot check live weather without the internet.")

    elif "age" in user:
        print("Bot : I'm just a Python program, so I don't have an age.")

    elif "color" in user:
        print("Bot : My favorite color is Blue!")

    elif "food" in user:
        print("Bot : I don't eat food, but I like Python code!")

    elif "calculate" in user:
        try:
            expression = user.replace("calculate", "").strip()
            result = eval(expression)
            print("Bot : Answer =", result)
        except:
            print("Bot : Please enter a valid mathematical expression.")

    elif user.isdigit():
        print("Bot : You entered the number", user)

    else:
        print("Bot : Sorry, I don't know the answer to that question.")