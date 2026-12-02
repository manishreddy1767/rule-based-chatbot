# chatbot.py
import logic_engine

def run_chatbot():
    print("====================================")
    print(" DecodeLabs Rule-Based AI Chatbot ")
    print(" Type 'exit' to kill the process.  ")
    print("====================================")
    
    while True:
        raw_input = input("\nYou: ")
        
        # PHASE 1: SANITIZE FOR THE KILL COMMAND
        # We use the engine's sanitizer to check for exit commands safely.
        sanitized_for_exit = logic_engine.sanitize_input(raw_input)
        
        if sanitized_for_exit == 'exit':
            print("Bot: Shutting down. Goodbye.")
            break 
            
        # PHASE 2: PROCESS & OUTPUT
        response = logic_engine.get_response(raw_input)
        print(f"Bot: {response}")

if __name__ == "__main__":
    run_chatbot()