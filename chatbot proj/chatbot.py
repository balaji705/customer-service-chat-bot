import random
import re

class CustomerServiceChatbot:

    def __init__(self):
        self.intents = {
            "greeting": {
                "patterns": ["hello", "hi", "hey", "good morning", "good evening"],
                "responses": [
                    "Hello! How can I assist you today?",
                    "Hi there! What can I help you with?",
                    "Welcome! Ask me anything about our services."
                ]
            },

            "order_status": {
                "patterns": ["order", "track", "status", "delivery"],
                "responses": [
                    "You can track your order in the 'My Orders' section.",
                    "Your order status is available under your account dashboard."
                ]
            },

            "refund": {
                "patterns": ["refund", "money back", "cancel order"],
                "responses": [
                    "Refunds are processed within 5-7 business days.",
                    "Your refund will be credited to your original payment method."
                ]
            },

            "return_policy": {
                "patterns": ["return", "replace", "exchange"],
                "responses": [
                    "Items can be returned within 30 days of delivery.",
                    "Our replacement policy allows exchanges within 30 days."
                ]
            },

            "payment": {
                "patterns": ["payment", "upi", "credit card", "debit card"],
                "responses": [
                    "We accept UPI, credit cards, debit cards, and net banking.",
                    "Multiple secure payment options are available."
                ]
            },

            "working_hours": {
                "patterns": ["hours", "open", "close", "timing"],
                "responses": [
                    "We are open from 9 AM to 9 PM, Monday to Saturday.",
                    "Our customer support is available 9 AM – 9 PM."
                ]
            }
        }

        self.fallback_responses = [
            "I'm sorry, I didn't understand that. Could you rephrase?",
            "Please contact customer support for further assistance.",
            "I’m not sure about that. Try asking something else!"
        ]

    def preprocess(self, text):
        text = text.lower()
        text = re.sub(r'[^\w\s]', '', text)
        return text

    
    def match_intent(self, user_input):
        user_input = self.preprocess(user_input)

        for intent, data in self.intents.items():
            for pattern in data["patterns"]:
                if pattern in user_input:
                    return random.choice(data["responses"])

        return random.choice(self.fallback_responses)

    def start_chat(self):
        print("\ Customer Service Chatbot")
        print("Type 'exit' to end the chat.\n")

        while True:
            user_input = input("You: ")

            if user_input.lower() == "exit":
                print("Bot: Thank you for contacting us. Have a great day!")
                break

            response = self.match_intent(user_input)
            print("Bot:", response)


if __name__ == "__main__":
    bot = CustomerServiceChatbot()
    bot.start_chat()
