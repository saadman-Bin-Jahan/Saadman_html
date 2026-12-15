

from textblob import TextBlob
import json
from datetime import datetime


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



def save_data():

    data = {
        "conversation_history": conversation_history,
        "sentiment_counts": sentiment_counts
    }

    with open("sentiment_data.json", "w") as file:
        json.dump(data, file, indent=4)



def show_statistics():

    print("\n========== SENTIMENT STATISTICS ==========")

    print("Positive:", sentiment_counts["Positive"])
    print("Negative:", sentiment_counts["Negative"])
    print("Neutral:", sentiment_counts["Neutral"])

    total = sum(sentiment_counts.values())

    print("Total analyzed:", total)

    print("==========================================\n")



def show_history():

    print("\n========== CONVERSATION HISTORY ==========")

    if len(conversation_history) == 0:
        print("No conversation history yet.")

    else:
        for item in conversation_history:
            print("You:", item["text"])
            print("Sentiment:", item["sentiment"])
            print()

    print("==========================================\n")



def reset_data():

    conversation_history.clear()

    for sentiment in sentiment_counts:
        sentiment_counts[sentiment] = 0

    save_data()

    print("\nAll sentiment data has been reset!\n")



def generate_report():

    total = sum(sentiment_counts.values())

    with open("final_report.txt", "w") as file:

        file.write("SENTIMENT SPY: MISSION REPORT\n")
        file.write("================================\n")

        file.write("Date: " + str(datetime.now()) + "\n\n")

        file.write("Total analyzed: " + str(total) + "\n")

        for sentiment, count in sentiment_counts.items():

            file.write(sentiment + ": " + str(count) + "\n")

        file.write("\n========== CONVERSATION HISTORY ==========\n")

        for item in conversation_history:

            file.write("\nYou: " + item["text"] + "\n")
            file.write("Sentiment: " + item["sentiment"] + "\n")

    print("\nFinal report generated successfully!")
    print("Saved as final_report.txt")



def chatbot():

    print("========================================")
    print("       SENTIMENT SPY: MISSION REPORT")
    print("========================================")

    print("\nWelcome, Agent!")
    print("Enter a sentence to analyze its sentiment.")

    print("\nAvailable Commands:")
    print("1. stats    - View sentiment statistics")
    print("2. history  - View conversation history")
    print("3. reset    - Reset all sentiment data")
    print("4. help     - Show available commands")
    print("5. exit     - End the mission")

    while True:

        user_input = input("\nAgent: ").strip()

        if user_input == "":
            print("Please enter something.")
            continue

        command = user_input.lower()

        if command == "exit":

            generate_report()
            save_data()

            print("\nMission completed. Goodbye, Agent!")
            break

        elif command == "stats":

            show_statistics()

        elif command == "history":

            show_history()

        elif command == "reset":

            reset_data()

        elif command == "help":

            print("\nAvailable Commands:")
            print("stats - View statistics")
            print("history - View conversation history")
            print("reset - Reset data")
            print("help - Show commands")
            print("exit - Exit chatbot")

        else:

            sentiment = analyze_sentiment(user_input)

            print("Sentiment:", sentiment)

            sentiment_counts[sentiment] += 1

            conversation_history.append({
                "text": user_input,
                "sentiment": sentiment
            })

            save_data()



chatbot()
