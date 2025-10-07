README.txt

SmartCafe Assistant
-------------------

1. Program Structure

This is a simple chatbot that runs in your terminal. It's made for SmartCafe to answer common customer questions like:

- “What drinks do you have?”
- “How much is a Hot Chocolate?”
- “When are you open on Friday?”

It works by reading data from a local file called `cafe_data.json`.

When you run the program, it interacts with you like a real assistant. You can ask about the drinks, their prices, or the café's working hours, and it will give friendly answers. You can keep chatting until you type `exit`, `quit`, or `bye`.


------------------------------------------------------------------------------

2. Class and Method Roles

- SmartCafeBot Class:
  - __init__(menu, drinks, opening_hours):
    Initializes the bot with menu data, list of drinks, and opening hours.
  - handle_query(query):
    Processes a user's question and returns the required response.
    Uses regex to identify question topics like the drinks available, pricing, or opening hours.
    Handles queries about drinks list, specific drink prices, and opening hours for specific days or the full week.
    If the drink request or the day request is not available in the `cafe_data.json` file, a list of all the available drinks or opening hours of the week will be presented.

- ResearchAgent Class:
  - __init__():
    Initializes an empty log to store conversation history.
  - record_query(query, response):
    Saves each user question and bot response pair in the log.
  - show_log():
    Returns the full conversation log.

- main() Function:
  - Loads café data from 'cafe_data.json'.
  - Instantiates SmartCafeBot and ResearchAgent objects.
  - Runs a continous while loop to accept user input, get a response from the bot, display output, and log interactions.
  - If the data file is missing, the program shows an error message and stops safely.

------------------------------------------------------------------------------

3. Regex Usage for Intent Detection

The bot uses regular expressions(regex) to figure out what you’re asking — like a smart search for keywords in your sentence.

Here’s how it works:

- If you ask about drinks, it looks for words like **drink, beverage, or offering**.
- If you ask about prices, it looks for **price, cost, how much, or menu**.
- If you ask about hours, it looks for words like **open, close, timing, or schedule**.
- If you mention a **day** (like Monday or Friday), it gives the hours for that day.
- If you mention a **drink by name** (like “Latte” or “Mocha”), it gives the price just for that one.

Example:  
If you type `How much is a Mocha?` → the bot will search for the word “mocha” in your question and match it exactly so it doesn’t confuse it with a word like “mochaccino.”

------------------------------------------------------------------------------

End of README.txt