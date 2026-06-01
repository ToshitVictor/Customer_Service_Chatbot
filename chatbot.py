print("===================================")
print(" CUSTOMER SERVICE CHATBOT")
print("===================================")
print("Type 'exit' to quit.\n")

while True:
    user = input("You: ").lower()

    if user == "exit":
        print("Bot: Thank you for contacting us. Goodbye!")
        break

    elif "hello" in user or "hi" in user:
        print("Bot: Hello! How can I help you today?")

    elif "order" in user:
        print("Bot: Please provide your Order ID to track your order.")

    elif "track" in user:
        print("Bot: You can track your order from the Orders section.")

    elif "refund" in user:
        print("Bot: Refunds are processed within 5-7 business days.")

    elif "return" in user:
        print("Bot: Products can be returned within 30 days of delivery.")

    elif "cancel" in user:
        print("Bot: Orders can be cancelled before they are shipped.")

    elif "contact" in user or "support" in user:
        print("Bot: Contact us at support@example.com or call +91-9876543210.")

    elif "payment" in user:
        print("Bot: We accept UPI, Debit Card, Credit Card, and Net Banking.")

    elif "delivery" in user:
        print("Bot: Standard delivery usually takes 3-5 business days.")

    else:
        print("Bot: I'm sorry, I couldn't understand your query. Can you rephrase it?")