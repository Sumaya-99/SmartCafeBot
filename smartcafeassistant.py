import json
import re

# SmartCafeBot: Handles user queries about menu, drinks, and opening hours
class SmartCafeBot:
    def __init__(self, menu, drinks, opening_hours):
        self.menu = menu
        self.drinks = drinks
        self.opening_hours = opening_hours

    def handle_query(self, query):
        # Convert the user’s input to lowercase so that pattern matching works regardless of capitalization.
        query = query.lower()  

        # Check if the query is about available drinks/beverages/offerings
        if re.search(r"\b(drinks?|beverages?|offerings?)\b", query):
            return "We offer the following drinks:\n- " + "\n- ".join(self.drinks)

        # Check if query asks about price, cost, or menu
        elif re.search(r"\b(price|cost|how much|menu)\b", query):
            # Try to find a specific drink in the query to give exact price
            for drink in self.drinks:
                if re.search(rf"\b{re.escape(drink.lower())}\b", query):
                    price = self.menu[drink]["price_usd"]
                    return f"The price of {drink} is AED {price:.2f}."
            # If no specific drink mentioned, return full menu with prices
            response = "Here's our menu with prices:\n"
            for item in self.drinks:
                price = self.menu[item]["price_usd"]
                response += f"- {item}: AED {price:.2f}\n"
            return response.strip()

        # Check if query asks about opening hours or schedule
        elif re.search(r"\b(hours|open|close|timing|schedule)\b", query):
            # Try to find a specific day mentioned
            days_pattern = r"(monday|tuesday|wednesday|thursday|friday|saturday|sunday)"
            day_match = re.search(days_pattern, query)
            if day_match:
                day = day_match.group(0).capitalize()
                if day in self.opening_hours:
                    return f"Our opening hours on {day} are {self.opening_hours[day]}."
                else:
                    return f"Sorry, I don't have opening hours for {day}."
            else:
                # No day specified, return full weekly hours
                response = "Our opening hours are:\n"
                for day, hours in self.opening_hours.items():
                    response += f"- {day}: {hours}\n"
                return response.strip()

        # If none of the above, respond with fallback message
        else:
            return "I'm sorry, I didn't understand your request. Try asking about our drinks, prices, or hours."

# ResearchAgent: This class tracks what the user asked and what the bot responded.
class ResearchAgent:
    def __init__(self):
        self.log = []

    def record_query(self, query, response):
        self.log.append({"query": query, "response": response})

    def show_log(self):
        return self.log


# MAIN PROGRAM

def main():
    # Load the cafe data from JSON
    try:
        with open("cafe_data.json", "r", encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        print("Error: 'cafe_data.json' file not found.")
        return

    menu = data.get("menu", {})
    drinks = data.get("drinks", [])
    hours = data.get("opening_hours", {})

    # Create bot and research agent instances
    bot = SmartCafeBot(menu, drinks, hours)
    agent = ResearchAgent()

    print("Welcome to SmartCafe! Ask me about drinks, prices, or our hours.")
    print("Type 'exit' to quit.\n")

    # Chat loop: keeps conversation going until user types exit command
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit", "bye"]:
            print("Bot: Thank you for visiting SmartCafe! Have a nice day!")
            break

        response = bot.handle_query(user_input)
        print("Bot:", response)

        # Log the interaction
        agent.record_query(user_input, response)


# Run the assistant
if __name__ == "__main__":
    main()
