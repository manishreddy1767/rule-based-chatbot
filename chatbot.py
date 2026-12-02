# chatbot.py
# Main execution file for the Rule-Based AI Chatbot.
import logic_engine

def run_chatbot():
    print("Chatbot initialized. Type 'exit' to quit.")
    # We will build the infinite loop here next
    print(logic_engine.get_response("test"))

if __name__ == "__main__":
    run_chatbot()