# Customer Service Chatbot

A simple rule-based customer service chatbot developed using Python. The chatbot responds to common customer queries such as order tracking, refunds, returns, payment methods, delivery information, and support contact details.

## Features

- Responds to customer greetings
- Provides order tracking assistance
- Answers refund-related queries
- Explains return policies
- Handles order cancellation requests
- Provides delivery information
- Lists accepted payment methods
- Shares customer support contact details
- Simple and beginner-friendly implementation

## Technologies Used

- Python
- Rule-Based Chatbot Logic
- Keyword Matching

## Project Structure

```text
Customer_Service_Chatbot/
│
├── chatbot.py
├── README.md
└── requirements.txt
```

## How It Works

1. User enters a query.
2. The chatbot converts the input to lowercase.
3. It searches for predefined keywords.
4. If a matching keyword is found, an appropriate response is displayed.
5. Otherwise, the chatbot asks the user to rephrase the query.

## Installation

Clone the repository:

```bash
git clone https://github.com/ToshitVictor/Customer_Service_Chatbot.git
```

Navigate to the project folder:

```bash
cd Customer_Service_Chatbot
```

Run the chatbot:

```bash
python chatbot.py
```

## Sample Interaction

```text
You: Hi
Bot: Hello! How can I help you today?

You: How can I get a refund?
Bot: Refunds are processed within 5-7 business days.

You: What payment methods do you accept?
Bot: We accept UPI, Debit Card, Credit Card, and Net Banking.

You: Bye
Bot: Thank you for contacting us. Have a great day!
```

## Future Enhancements

- Add NLP-based intent recognition
- Integrate with a database for real order tracking
- Develop a graphical user interface (GUI)
- Add voice-based interaction
- Deploy as a web application

## Applications

- Customer Support Systems
- E-commerce Websites
- FAQ Automation
- Help Desk Solutions

## Author

**Toshit Victor**
