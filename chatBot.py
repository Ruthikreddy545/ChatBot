

def chatbot_response(user_input):
    # Convert input to lowercase for better matching
    user_input = user_input.lower()

    if "hello" in user_input or "hi" in user_input:
        return "Hello! How can I assist you today?"
    elif "how are you" in user_input:
        return "I'm just a bot, but I'm doing great! How about you?"
    elif "your name" in user_input:
        return "I'm a simple rule-based chatbot created for the InternPe AI/ML internship task."
    elif "what is ai" in user_input:
        return "AI stands for Artificial Intelligence, which enables machines to mimic human intelligence."
    elif "what is ml" in user_input or "machine learning" in user_input:
        return "Machine Learning is a subset of AI that allows systems to learn from data and improve over time."
    elif "bye" in user_input or "goodbye" in user_input:
        return "Goodbye! Have a great day ahead!"
    elif "internpe" in user_input:
        return "InternPe is a platform that provides internships and learning opportunities for students."
    else:
        return "I'm not sure how to respond to that. Can you try rephrasing your question?"

def run_chatbot():
    print("🤖 Chatbot: Hello! I am your rule-based chatbot. Type 'bye' to exit.")
    while True:
        user_input = input("You: ")
        response = chatbot_response(user_input)
        print(f"🤖 Chatbot: {response}")
        if "bye" in user_input.lower():
            break

if __name__ == "__main__":
    run_chatbot()