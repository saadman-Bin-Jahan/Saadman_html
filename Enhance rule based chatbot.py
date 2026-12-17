


import re
import random
import json
from datetime import datetime
from zoneinfo import ZoneInfo

try:
    from colorama import Fore, Style, init
    init(autoreset=True)
except ImportError:
    class Fore:
        GREEN = CYAN = YELLOW = RED = MAGENTA = WHITE = ""

    class Style:
        RESET_ALL = ""

MEMORY_FILE = "chat_history.json"


def load_memory():
    try:
        with open(MEMORY_FILE, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_memory(history):
    with open(MEMORY_FILE, "w") as file:
        json.dump(history, file, indent=4)


history = load_memory()


greetings = ["hello", "hi", "hey", "good morning",
             "good afternoon", "good evening"]

goodbyes = ["bye", "goodbye", "see you", "exit", "quit"]

thanks = ["thanks", "thank you", "appreciate it"]

feelings = ["how are you", "how do you feel"]

weather_keywords = ["weather", "temperature", "rain",
                    "sunny", "forecast", "climate"]

news_keywords = ["news", "headlines", "updates",
                 "current events"]

time_keywords = ["time", "clock", "local time"]

help_keywords = ["help", "commands", "what can you do"]



def get_weather():
    conditions = [
        ("Sunny", 30),
        ("Cloudy", 27),
        ("Rainy", 25),
        ("Partly cloudy", 29),
        ("Thunderstorms", 26)
    ]

    condition, temperature = random.choice(conditions)

    return (f"Simulated weather: {condition}, "
            f"temperature: {temperature}°C.")


def get_news():
    news = [
        "Technology: Artificial intelligence continues to develop.",
        "Sports: Cricket fans are following international matches.",
        "Science: Researchers are exploring new space technologies.",
        "Environment: Scientists emphasize the importance of climate action."
    ]

    return "\n".join(news)


def get_city_time(city):
    cities = {
        "dhaka": "Asia/Dhaka",
        "london": "Europe/London",
        "new york": "America/New_York",
        "tokyo": "Asia/Tokyo",
        "dubai": "Asia/Dubai",
        "sydney": "Australia/Sydney",
        "paris": "Europe/Paris",
        "mumbai": "Asia/Kolkata"
    }

    city = city.lower().strip()

    if city in cities:
        current_time = datetime.now(
            ZoneInfo(cities[city])
        )

        return f"The local time in {city.title()} is {current_time.strftime('%I:%M:%S %p')}."

    return "Sorry, I don't recognize that city."



def contains_keyword(message, keywords):
    for keyword in keywords:
        pattern = r"\b" + re.escape(keyword) + r"\b"

        if re.search(pattern, message, re.IGNORECASE):
            return True

    return False



def chatbot_response(message):

    message = message.strip().lower()

    if not message:
        return "Please type something!"

    if contains_keyword(message, greetings):
        return random.choice([
            "Hello! How can I help you?",
            "Hi there! Nice to meet you!",
            "Hey! What would you like to talk about?"
        ])

    elif contains_keyword(message, goodbyes):
        return "Goodbye! Have a wonderful day!"

    elif contains_keyword(message, thanks):
        return "You're welcome! Happy to help."

    elif contains_keyword(message, feelings):
        return "I'm functioning perfectly! How are you?"

    elif contains_keyword(message, weather_keywords):
        return get_weather()

    elif contains_keyword(message, news_keywords):
        return get_news()

    elif contains_keyword(message, time_keywords):

        city_match = re.search(
            r"\b(?:in|at|for)\s+([a-zA-Z ]+?)(?:\s*\?|$)",
            message
        )

        if city_match:
            city = city_match.group(1).strip()
            return get_city_time(city)

        return "Which city's time would you like to know?"

    elif contains_keyword(message, help_keywords):
        return (
            "I can help you with:\n"
            "1. Greetings and conversations\n"
            "2. Simulated weather information\n"
            "3. Simulated news updates\n"
            "4. Local time in different cities\n"
            "5. General questions and responses\n"
            "6. Remembering previous conversations"
        )

    name_match = re.search(
        r"\bmy name is ([a-zA-Z ]+)",
        message
    )

    if name_match:
        name = name_match.group(1).strip().title()
        return f"Nice to meet you, {name}!"

    return random.choice([
        "Interesting! Tell me more.",
        "I'm not sure I understand. Could you rephrase that?",
        "That's something worth discussing!",
        "Can you explain that a little more?",
        "I am still learning. Try asking me something else!"
    ])



def main():

    print(Fore.CYAN + "=" * 45)
    print("       ENHANCED RULE-BASED CHATBOT")
    print("=" * 45)

    print(Fore.GREEN + "Chatbot: Hello! Welcome!")
    print("Type 'help' to see my capabilities.")
    print("Type 'exit' to close the chatbot.\n")

    while True:

        user_input = input(Fore.YELLOW + "You: ")

        response = chatbot_response(user_input)

        print(Fore.GREEN + "Bot: " + response + "\n")

        history.append({
            "user": user_input,
            "bot": response
        })

        save_memory(history)

        if contains_keyword(user_input.lower(), goodbyes):
            break



if __name__ == "__main__":
    main()
