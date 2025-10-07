SmartCafe Assistant
A Python-based intelligent chatbot for SmartCafe that provides automated customer service through a command-line interface. The assistant answers common queries about menu items, pricing, and operating hours using natural language processing.
🎯 Features

Menu Inquiries: Browse available drinks and beverages
Price Queries: Get instant pricing information for specific items
Operating Hours: Check opening and closing times for any day of the week
Natural Language Processing: Uses regex-based intent detection for conversational queries
Conversation Logging: Tracks all interactions for quality assurance and analytics

🚀 Quick Start
Prerequisites

Python 3.7 or higher
cafe_data.json file in the same directory

Installation
bash# Clone the repository
git clone https://github.com/yourusername/smartcafe-assistant.git
cd smartcafe-assistant

# Run the program
python smartcafe_bot.py
Usage
Start the chatbot and interact naturally:
Welcome to SmartCafe Assistant!
You: What drinks do you have?
Bot: We offer: Espresso, Latte, Cappuccino, Mocha, Hot Chocolate...

You: How much is a Latte?
Bot: A Latte costs $4.50

You: When are you open on Friday?
Bot: We're open Friday from 8:00 AM to 10:00 PM

You: exit
Bot: Thank you for visiting SmartCafe! Have a great day!
📁 Project Structure
smartcafe-assistant/
│
├── smartcafe_bot.py      # Main application file
├── cafe_data.json        # Menu and hours data
└── README.md             # Documentation
🏗️ Architecture
Class Structure
SmartCafeBot
Main chatbot class handling customer queries.
Methods:

__init__(menu, drinks, opening_hours): Initializes bot with café data
handle_query(query): Processes user input and returns appropriate response

Query Types Supported:

Drinks list: "What drinks do you have?" / "Show me the menu"
Specific pricing: "How much is [drink]?" / "Price of [drink]"
Operating hours: "When are you open?" / "What time do you close on [day]?"

ResearchAgent
Conversation logging and analytics class.
Methods:

__init__(): Initializes empty conversation log
record_query(query, response): Stores query-response pairs
show_log(): Returns complete conversation history

Intent Detection
The bot uses regular expressions for intent recognition:
IntentRegex PatternExample QueriesDrinks Listdrink|beverage|offering|menu"What drinks do you have?"Pricingprice|cost|how much"How much is a Mocha?"Hoursopen|close|timing|schedule|hours"When are you open?"Specific DayDay names (Monday-Sunday)"Are you open on Friday?"Specific DrinkDrink names from menu"Price of Latte?"
Data Format
The cafe_data.json file should follow this structure:
json{
  "menu": {
    "Espresso": 3.50,
    "Latte": 4.50,
    "Cappuccino": 4.00,
    "Mocha": 5.00
  },
  "opening_hours": {
    "Monday": "8:00 AM - 9:00 PM",
    "Tuesday": "8:00 AM - 9:00 PM",
    "Friday": "8:00 AM - 10:00 PM"
  }
}
🛠️ Technical Details
Technologies:

Python 3.x
Regular Expressions (re module)
JSON file handling

Error Handling:

Missing data file detection
Invalid drink/day name fallback responses
Case-insensitive query matching

📝 Example Interactions
python# Drinks inquiry
"What beverages do you offer?" 
→ Lists all available drinks

# Price check
"How much does a Hot Chocolate cost?"
→ Returns specific price

# Hours for specific day
"What time do you open on Saturday?"
→ Returns Saturday hours or full week schedule if day not specified

# Unrecognized drink
"How much is a Frappuccino?"
→ Returns full menu (drink not in database)
🔧 Customization
To add new drinks or modify hours:

Edit cafe_data.json
Add items to the menu object with pricing
Update opening_hours with new schedule
Restart the bot

🚀 Future Enhancements

 Web interface using Flask/Django
 Database integration (PostgreSQL/MongoDB)
 Machine learning for improved intent recognition
 Multi-language support
 Order placement functionality
 Payment integration

