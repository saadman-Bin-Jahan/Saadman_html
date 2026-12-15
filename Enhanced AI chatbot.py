


from textblob import TextBlob
import json
from datetime import datetime
import random


conversation_history = []

sentiment_counts = {
    "Positive": 0,
    "Negative": 0,
    "Neutral": 0
}


def analyze_sentiment(text):

    analysis = TextBlob(text)
    polarity = analysis.sentiment.polarity

    if polarity > 0:
        return "Positive"

    elif polarity < 0:
        return "Negative"

    else:
        return "Neutral"



def emotion_response(sentiment):

    responses = {

        "Positive": [
            "That's wonderful! Keep smiling!",
            "I'm glad to hear that!",
            "Amazing! Tell me more!",
            "That's great news!"
        ],

        "Negative": [
            "I'm sorry to hear that.",
            "I hope things get better soon.",
            "Would you like to talk about it?",
            "Don't give up! Things can improve."
        ],

        "Neutral": [
            "Interesting! Tell me more.",
            "I see. What else is happening?",
            "Thanks for sharing that.",
            "That's something worth discussing."
        ]
    }

    return random.choice(responses[sentiment])



def choose_topic():

    topics = {

        "school": [
            "What is your favourite subject?",
            "Do you enjoy going to school?",
            "What did you learn today?"
        ],

        "sports": [
            "Which sport do you like most?",
            "Do you enjoy playing cricket?",
            "Who is your favourite player?"
        ],

        "weather": [
            "Do you like rainy days?",
            "What is your favourite season?",
            "Do you enjoy thunderstorms?"
        ],

        "hobbies": [
            "What do you do in your free time?",
            "Do you enjoy drawing?",
            "What is your favourite hobby?"
        ],

        "technology": [
            "Do you enjoy using computers?",
            "What do you think about artificial intelligence?",
            "What is your favourite gadget?"
        ],

        "daily life": [
            "How was your day?",
            "What did you do today?",
            "Did anything interesting happen?"
        ]
    }

    print("\nAvailable Topics:")

    for topic in topics:
        print("-", topic.title())

    choice = input("\nChoose a topic: ").lower().strip()

    if choice in topics:
        print("\nChatbot:", random.choice(topics[choice]))

    else:
        print("\nChatbot: Sorry, that topic is not available.")



def save_data():

    data = {
        "conversation_history": conversation_history,
        "sentiment_counts": sentiment_counts
    }

    with open("sentiment_data.json", "w") as file:
        json.dump(data, file, indent=4)



def show_statistics():

    print("\n========== SENTIMENT STATISTICS ==========")

    for sentiment, count in sentiment_counts.items():
        print(sentiment + ":", count)

    total = sum(sentiment_counts.values())

    print("Total analyzed:", total)

    print("==========================================\n")



def show_history():

    print("\n========== CONVERSATION HISTORY ==========")

    if not conversation_history:
        print("No conversation history yet.")

    else:
        for item in conversation_history:

            print("\nYou:", item["text"])
            print("Sentiment:", item["sentiment"])

    print("\n==========================================\n")



def reset_data():

    conversation_history.clear()

    for sentiment in sentiment_counts:
        sentiment_counts[sentiment] = 0

    save_data()

    print("\nAll data has been reset!")



def chat_session():

    print("\n================================")
    print("       NEW CHAT SESSION")
    print("================================")

    print("Chatbot: Hello! Welcome back, Agent!")
    print("Chatbot: How are you feeling today?")

    while True:

        user_input = input("\nYou: ").strip()

        if not user_input:
            print("Chatbot: Please enter a message.")
            continue

        command = user_input.lower()


        if command == "end":
            print("\nChatbot: Conversation ended!")
            return


        sentiment = analyze_sentiment(user_input)

        print("\nSentiment:", sentiment)

        print("Chatbot:", emotion_response(sentiment))

        sentiment_counts[sentiment] += 1

        conversation_history.append({
            "text": user_input,
            "sentiment": sentiment,
            "time": str(datetime.now())
        })

        save_data()



def generate_report():

    total = sum(sentiment_counts.values())

    with open("final_report.txt", "w") as file:

        file.write("SENTIMENT SPY: MISSION REPORT\n")
        file.write("================================\n")

        file.write("Date: " + str(datetime.now()) + "\n\n")

        file.write("Total analyzed: " + str(total) + "\n\n")

        for sentiment, count in sentiment_counts.items():
            file.write(sentiment + ": " + str(count) + "\n")

        file.write("\n========== CONVERSATION HISTORY ==========\n")

        for item in conversation_history:

            file.write("\nYou: " + item["text"] + "\n")
            file.write("Sentiment: " + item["sentiment"] + "\n")

    print("\nFinal mission report generated!")



def chatbot():

    print("========================================")
    print("      SENTIMENT SPY: MISSION REPORT")
    print("========================================")

    print("\nWelcome, Agent!")

    while True:

        print("\n========== MAIN MENU ==========")
        print("1. Start Conversation")
        print("2. Choose Conversation Topic")
        print("3. View Statistics")
        print("4. View Conversation History")
        print("5. Reset Data")
        print("6. Exit Program")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            chat_session()

            repeat = input(
                "\nWould you like to start another conversation? (yes/no): "
            ).lower().strip()

            if repeat == "yes":
                print("\nChatbot: Great! Let's start again!")

            else:
                print("\nChatbot: Returning to the main menu.")

        elif choice == "2":
            choose_topic()

        elif choice == "3":
            show_statistics()

        elif choice == "4":
            show_history()

        elif choice == "5":
            confirm = input(
                "Are you sure you want to reset all data? (yes/no): "
            ).lower().strip()

            if confirm == "yes":
                reset_data()

            else:
                print("Reset cancelled.")

        elif choice == "6":
            generate_report()
            save_data()

            print("\nMission completed. Goodbye, Agent!")
            break

        else:
            print("\nInvalid choice. Please try again.")



chatbot()
